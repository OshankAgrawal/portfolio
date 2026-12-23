import logging

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from ..schemas import Contact, Error, Failure, Health, Receipt
from ..services import AttemptLimit, submit

router = APIRouter(prefix="/api/v1")
limit = AttemptLimit()


def failure(
    status: int, code: str, message: str, fields: dict[str, str] | None = None
) -> JSONResponse:
    body = Failure(error=Error(code=code, message=message, fields=fields))
    return JSONResponse(body.model_dump(exclude_none=True), status_code=status)


@router.get("/health")
def health() -> Health:
    return Health()


@router.post(
    "/contact",
    status_code=201,
    response_model=Receipt,
    responses={s: {"model": Failure} for s in (422, 429, 500)},
)
def contact(data: Contact, request: Request) -> Receipt | JSONResponse:
    try:
        return submit(data)
    except Exception as exc:
        logging.getLogger("portfolio").error(
            '{"event":"contact_failed","type":"%s"}', type(exc).__name__
        )
        return failure(
            500, "INTERNAL_ERROR", "Unable to submit your message right now."
        )
