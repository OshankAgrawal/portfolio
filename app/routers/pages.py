from fastapi import APIRouter, HTTPException, Request, Response
from fastapi.templating import Jinja2Templates

from .. import content
from ..core import ROOT, settings

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory=ROOT / "templates")
visible = [p for p in content.projects if not (settings.production and p.review)]


def render(
    request: Request,
    key: str,
    status: int = 200,
    project: content.Project | None = None,
) -> Response:
    section = content.sections.get(key)
    title = project.title if project else content.titles[key]
    description = (
        project.summary
        if project
        else (section[1] if section else content.descriptions[key])
    )
    return templates.TemplateResponse(
        request=request,
        name="page.html",
        status_code=status,
        context=dict(
            key=key,
            title=title,
            description=description,
            section=section,
            project=project,
            projects=visible,
            profile=content,
        ),
    )


@router.get("/")
def home(request: Request) -> Response:
    return render(request, "")


@router.get("/projects/{slug}")
def detail(request: Request, slug: str) -> Response:
    for project in visible:
        if project.slug == slug:
            return render(request, "projects", project=project)
    raise HTTPException(404)


@router.get("/{key}")
def page(request: Request, key: str) -> Response:
    if key not in content.titles or key == "404":
        raise HTTPException(404)
    return render(request, key)
