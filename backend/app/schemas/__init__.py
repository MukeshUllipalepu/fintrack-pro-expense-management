"""Pydantic request/response schemas."""

from app.schemas.common import MessageResponse, PaginatedResponse, TokenResponse
from app.schemas.dashboard import DashboardResponse, RecentTransaction
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseFilterParams,
    ExpenseResponse,
    ExpenseUpdate,
)
from app.schemas.report import (
    CategoryReportItem,
    CategoryReportResponse,
    DailyReportItem,
    DailyReportResponse,
    MonthlyReportItem,
    MonthlyReportResponse,
    ReportSummary,
)
from app.schemas.user import UserLogin, UserRegister, UserResponse, UserUpdate

__all__ = [
    "MessageResponse",
    "PaginatedResponse",
    "TokenResponse",
    "UserRegister",
    "UserLogin",
    "UserResponse",
    "UserUpdate",
    "ExpenseCreate",
    "ExpenseUpdate",
    "ExpenseResponse",
    "ExpenseFilterParams",
    "DashboardResponse",
    "RecentTransaction",
    "MonthlyReportItem",
    "CategoryReportItem",
    "DailyReportItem",
    "ReportSummary",
    "MonthlyReportResponse",
    "CategoryReportResponse",
    "DailyReportResponse",
]
