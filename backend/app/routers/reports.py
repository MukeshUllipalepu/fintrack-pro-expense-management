"""
Analytics and report API routes (protected).
"""

from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse

from app.auth import get_current_active_user
from app.models.user import User
from app.schemas.report import (
    CategoryReportResponse,
    DailyReportResponse,
    MonthlyReportResponse,
)
from app.services.dependencies import get_report_service
from app.services.report_service import ReportService, ReportType

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get(
    "/monthly",
    response_model=MonthlyReportResponse,
    summary="Monthly expense report",
)
def monthly_report(
    date_from: Annotated[date | None, Query(description="Filter from date (inclusive)")] = None,
    date_to: Annotated[date | None, Query(description="Filter to date (inclusive)")] = None,
    current_user: User = Depends(get_current_active_user),
    report_service: ReportService = Depends(get_report_service),
) -> MonthlyReportResponse:
    """Pandas-powered monthly spending breakdown with summary statistics."""
    return report_service.get_monthly_report(current_user, date_from, date_to)


@router.get(
    "/category",
    response_model=CategoryReportResponse,
    summary="Category-wise expense report",
)
def category_report(
    date_from: Annotated[date | None, Query(description="Filter from date (inclusive)")] = None,
    date_to: Annotated[date | None, Query(description="Filter to date (inclusive)")] = None,
    current_user: User = Depends(get_current_active_user),
    report_service: ReportService = Depends(get_report_service),
) -> CategoryReportResponse:
    """Pandas-powered category breakdown with percentage share."""
    return report_service.get_category_report(current_user, date_from, date_to)


@router.get(
    "/daily",
    response_model=DailyReportResponse,
    summary="Daily expense report",
)
def daily_report(
    date_from: Annotated[date | None, Query(description="Filter from date (inclusive)")] = None,
    date_to: Annotated[date | None, Query(description="Filter to date (inclusive)")] = None,
    current_user: User = Depends(get_current_active_user),
    report_service: ReportService = Depends(get_report_service),
) -> DailyReportResponse:
    """Pandas-powered daily spending breakdown."""
    return report_service.get_daily_report(current_user, date_from, date_to)


@router.get(
    "/export",
    summary="Export report to CSV",
    response_class=StreamingResponse,
)
def export_report(
    report_type: Annotated[
        ReportType,
        Query(description="Report type: monthly, category, daily, or all"),
    ] = ReportType.MONTHLY,
    date_from: Annotated[date | None, Query(description="Filter from date (inclusive)")] = None,
    date_to: Annotated[date | None, Query(description="Filter to date (inclusive)")] = None,
    current_user: User = Depends(get_current_active_user),
    report_service: ReportService = Depends(get_report_service),
) -> StreamingResponse:
    """Download the selected report as a CSV file."""
    filename, csv_content = report_service.export_csv(
        current_user, report_type, date_from, date_to
    )
    return StreamingResponse(
        iter([csv_content]),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
