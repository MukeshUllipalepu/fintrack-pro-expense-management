"""
Pydantic schemas for analytics and report endpoints.
"""

from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class MonthlyReportItem(BaseModel):
    """Total spending grouped by year-month."""

    year: int
    month: int
    month_label: str
    total_amount: Decimal
    transaction_count: int


class CategoryReportItem(BaseModel):
    """Total spending grouped by category."""

    category: str
    total_amount: Decimal
    transaction_count: int
    percentage: Decimal = Field(..., description="Share of total spending (0-100)")


class DailyReportItem(BaseModel):
    """Total spending grouped by calendar day."""

    expense_date: date
    total_amount: Decimal
    transaction_count: int


class ReportSummary(BaseModel):
    """High-level statistics computed across the user's expenses."""

    average_monthly_spending: Decimal
    highest_expense: Decimal
    lowest_expense: Decimal
    total_expenses: Decimal
    total_transactions: int


class MonthlyReportResponse(BaseModel):
    """Monthly breakdown with summary statistics."""

    summary: ReportSummary
    monthly: list[MonthlyReportItem]


class CategoryReportResponse(BaseModel):
    """Category breakdown with summary statistics."""

    summary: ReportSummary
    categories: list[CategoryReportItem]


class DailyReportResponse(BaseModel):
    """Daily breakdown with summary statistics."""

    summary: ReportSummary
    daily: list[DailyReportItem]
