from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import ConflictError, NotFoundError


def register_error_handlers(app) -> None:
    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"error": {"code": "not_found", "message": exc.message}})

    @app.exception_handler(ConflictError)
    async def conflict_handler(request: Request, exc: ConflictError):
        return JSONResponse(status_code=409, content={"error": {"code": "conflict", "message": exc.message}})
