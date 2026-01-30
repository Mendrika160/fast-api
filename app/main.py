import logging
import os
import time

from fastapi import FastAPI
from sqlalchemy import text

from app.api import api_router
from app.core.error_handlers import register_error_handlers
from app.db.session import get_engine

LOG_DIR = os.getenv("LOG_DIR", "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_PATH = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_PATH),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger("app")


def create_app() -> FastAPI:
    app = FastAPI(title="Demo FastAPI")
    register_error_handlers(app)
    app.include_router(api_router)

    @app.middleware("http")
    async def log_requests(request, call_next):
        start = time.time()
        response = await call_next(request)
        duration_ms = (time.time() - start) * 1000
        logger.info(
            "%s %s -> %s (%.2f ms)",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
        )
        return response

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
