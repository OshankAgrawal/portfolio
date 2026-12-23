import re
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.pool import StaticPool

from app import content, notifications, repositories
from app.core import Settings
from app.main import app
from app.models import Base, ContactMessage
from app.routers import api
from app.services import AttemptLimit

client = TestClient(app)
endpoint = "/api/v1/contact"
data = {
    "name": "  Test User ",
    "email": "qa@example.com",
    "message": "Testing the form.",
}


@pytest.fixture(autouse=True)
def database(monkeypatch):
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    monkeypatch.setattr(repositories, "engine", engine)
    monkeypatch.setattr(api, "limit", AttemptLimit())
    yield engine
    engine.dispose()


def test_routes():
    titles = set()
    links = set()
    active_paths = ["/", "/projects"] + [
        "/projects/" + p.slug for p in content.projects
    ]
    for path in active_paths:
        result = client.get(path)
        assert result.status_code == 200, path
        title = re.findall("<title>(.*?)</title>", result.text)[0]
        assert title not in titles
        titles.add(title)
        links.update(
            match.split("#")[0]
            for match in re.findall('(?:href|src)="(/[^"?]*)"', result.text)
            if match.split("#")[0]
        )
    # Home page shows exactly 4 featured projects and preview modal
    home_html = client.get("/").text
    assert home_html.count("data-project-preview") == 4
    assert 'id="project-modal"' in home_html
    assert 'id="contact"' in home_html
    # All projects page shows all visible projects
    projects_html = client.get("/projects").text
    assert projects_html.count("data-project-preview") == len(content.projects)
    # Case study page includes Back to Portfolio and Prev/Next nav
    detail_html = client.get("/projects/lexient").text
    assert "Back to Portfolio" in detail_html
    assert "Previous project" in detail_html and "Next project" in detail_html
    for link in links:
        assert client.get(link).status_code == 200, link
    # Deleted standalone routes and private paths return branded 404
    for path in [
        "/about",
        "/experience",
        "/skills",
        "/education",
        "/certifications",
        "/learning",
        "/contact",
        "/resume",
        "/bad",
        "/projects/unknown",
        "/Data-Source/LinkedIn%20data.pdf",
        "/.env",
    ]:
        result = client.get(path)
        assert result.status_code == 404 and "Page not found" in result.text, path
    assert client.get("/api/v1/health").json() == {"status": "ok"}


def test_saved(database):
    assert client.post(endpoint, json=data).status_code == 201
    with database.connect() as conn:
        row = conn.execute(select(ContactMessage)).one()
        assert row.name == "Test User" and row.subject is None and row.created_at


@pytest.mark.parametrize(
    "update",
    [
        {"email": "invalid"},
        {"name": " "},
        {"name": "x" * 81},
        {"message": " "},
        {"message": "x" * 5001},
        {"subject": "x" * 121},
        {"website": "spam"},
    ],
)
def test_rejected(update, database):
    result = client.post(endpoint, json=data | update)
    assert (
        result.status_code == 422
        and result.json()["error"]["code"] == "VALIDATION_ERROR"
    )
    with database.connect() as conn:
        assert not conn.execute(select(ContactMessage)).first()


def test_limit():
    for _ in range(5):
        assert client.post(endpoint, json={}).status_code == 422
    assert client.post(endpoint, json=data).status_code == 429


def test_storage_failure(database):
    Base.metadata.drop_all(database)
    result = client.post(endpoint, json=data)
    assert (
        result.status_code == 500 and result.json()["error"]["code"] == "INTERNAL_ERROR"
    )
    assert "sqlite" not in result.text and data["email"] not in result.text


def test_security_headers_and_resume_gate():
    response = client.get("/")
    assert response.status_code == 200
    assert response.headers["x-content-type-options"] == "nosniff"
    assert "default-src 'self'" in response.headers["content-security-policy"]
    assert client.get("/resume/download").status_code == 404


def test_retention_dry_run_and_apply(database):
    assert client.post(endpoint, json=data).status_code == 201
    future = datetime.now(UTC) + timedelta(days=1)
    assert repositories.expired_messages(future, apply=False) == 1
    with database.connect() as conn:
        assert conn.execute(select(ContactMessage)).first() is not None
    assert repositories.expired_messages(future, apply=True) == 1
    with database.connect() as conn:
        assert conn.execute(select(ContactMessage)).first() is None


def test_notification_noop_when_disabled():
    cfg = Settings(database_url="sqlite://", smtp_enabled=False)
    notifications.notify(cfg)


def test_notification_logs_error_safely(monkeypatch, caplog):
    def boom(*args, **kwargs):
        raise OSError("smtp down")

    monkeypatch.setattr(notifications.smtplib, "SMTP_SSL", boom)
    cfg = Settings(
        database_url="sqlite://",
        smtp_enabled=True,
        smtp_host="smtp.example.com",
        smtp_port=465,
        smtp_user="user",
        smtp_password="secret-password",
        smtp_from="noreply@example.com",
        notify_to="owner@example.com",
    )
    with caplog.at_level("WARNING", logger="portfolio"):
        notifications.notify(cfg)
    assert "notification_failed" in caplog.text
    assert "secret-password" not in caplog.text

