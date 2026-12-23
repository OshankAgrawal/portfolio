import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.pool import StaticPool

from app import content, repositories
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
    for path in ["/" + k for k in content.titles if k != "404"] + [
        "/projects/" + p.slug for p in content.projects
    ]:
        result = client.get(path)
        assert result.status_code == 200, path
        title = re.findall("<title>(.*?)</title>", result.text)[0]
        assert title not in titles
        titles.add(title)
        links.update(re.findall('(?:href|src)="(/[^"]*)"', result.text))
    for link in links:
        assert client.get(link).status_code == 200, link
    for path in [
        "/bad",
        "/projects/unknown",
        "/Data-Source/LinkedIn%20data.pdf",
        "/.env",
    ]:
        result = client.get(path)
        assert result.status_code == 404 and "Page not found" in result.text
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
