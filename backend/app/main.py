"""
FastAPI application entry point.

Initializes the app, CORS, routers (added in later modules), and database tables.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import init_db
from app.routers import auth_router, dashboard_router, expenses_router, reports_router, users_router

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Run startup and shutdown logic for the application."""
    init_db()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Production-ready expense tracking API with JWT authentication.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(expenses_router)
app.include_router(dashboard_router)
app.include_router(reports_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Lightweight health endpoint for uptime checks."""
    return {"status": "ok", "app": settings.app_name}
