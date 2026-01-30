from fastapi import APIRouter

from app.routes.health import router as health_router
from app.features.accounts.routes import router as accounts_router
from app.features.users.routes import router as users_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router, tags=["health"])
api_router.include_router(users_router, tags=["users"])
api_router.include_router(accounts_router, tags=["accounts"])
