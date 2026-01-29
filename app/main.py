from fastapi import FastAPI

from app.api import api_router


def create_app() -> FastAPI:
    app = FastAPI(title="Demo FastAPI")
    app.include_router(api_router)
    return app


app = create_app()
