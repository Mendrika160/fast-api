import logging

from fastapi import FastAPI
from sqlalchemy import text

from app.api import api_router
from app.core.error_handlers import register_error_handlers
from app.db.session import get_engine

logger = logging.getLogger("uvicorn.error")


def create_app() -> FastAPI:
    app = FastAPI(title="Demo FastAPI")
    register_error_handlers(app)
    app.include_router(api_router)

    @app.on_event("startup")
    def verify_db_connection() -> None:
        try:
            engine = get_engine()
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            logger.info("DB connection: OK")
        except Exception:
            logger.exception("DB connection: FAILED")
            raise

    return app


app = create_app()
