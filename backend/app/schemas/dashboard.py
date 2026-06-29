"""
Pydantic schemas for dashboard summary endpoints.
"""

from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class RecentTransaction(BaseModel):
    """Lightweight expense row for the dashboard recent-activity list."""

    id: int
    amount: Decimal
    category: str
    description: str | None
    expense_date: date

    model_config = ConfigDict(from_attributes=True)


class DashboardResponse(BaseModel):
    """Aggregated spending metrics for the authenticated user."""

    total_expenses: Decimal
    this_month_expenses: Decimal
    last_month_expenses: Decimal
    highest_spending_category: str | None
    highest_spending_category_amount: Decimal
    total_transactions: int
    recent_transactions: list[RecentTransaction]
