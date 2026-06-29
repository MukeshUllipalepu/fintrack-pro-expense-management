"""
Dashboard API routes (protected).
"""

from fastapi import APIRouter, Depends

from app.auth import get_current_active_user
from app.models.user import User
from app.schemas.dashboard import DashboardResponse
from app.services.dependencies import get_dashboard_service
from app.services.dashboard_service import DashboardService

router = APIRouter(tags=["Dashboard"])


@router.get(
    "/dashboard",
    response_model=DashboardResponse,
    summary="Get dashboard summary metrics",
)
def get_dashboard(
    current_user: User = Depends(get_current_active_user),
    dashboard_service: DashboardService = Depends(get_dashboard_service),
) -> DashboardResponse:
    """
    Return spending overview: totals, monthly comparison, top category,
    transaction count, and recent transactions.
    """
    return dashboard_service.get_dashboard(current_user)
