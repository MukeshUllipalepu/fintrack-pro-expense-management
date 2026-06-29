"""API route modules."""

from app.routers.auth import router as auth_router
from app.routers.dashboard import router as dashboard_router
from app.routers.expenses import router as expenses_router
from app.routers.reports import router as reports_router
from app.routers.users import router as users_router

__all__ = ["auth_router", "users_router", "expenses_router", "dashboard_router", "reports_router"]
