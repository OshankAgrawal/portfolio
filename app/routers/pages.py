from fastapi import APIRouter, HTTPException, Request, Response
from fastapi.responses import FileResponse
from fastapi.templating import Jinja2Templates

from .. import content
from ..core import ROOT, settings

router = APIRouter(include_in_schema=False)
templates = Jinja2Templates(directory=ROOT / "templates")
visible = [p for p in content.projects if not (settings.production and p.review)]
resume_pdf = ROOT.parent / ".local" / "approved-resume.pdf"

def resume_ready() -> bool:
    if not settings.resume_enabled or not resume_pdf.is_file() or resume_pdf.is_symlink():
        return False
    with resume_pdf.open("rb") as stream:
        return stream.read(5) == b"%PDF-"

@router.get("/resume/download")
def download() -> FileResponse:
    if not resume_ready():
        raise HTTPException(404)
    return FileResponse(resume_pdf, filename="Oshank-Agrawal-Resume.pdf",media_type="application/pdf",headers={"Cache-Control":"no-store"})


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
            retention_days=settings.retention_days,
            downloadable=key=="resume" and resume_ready(),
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
