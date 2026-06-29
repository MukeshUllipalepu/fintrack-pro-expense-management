"""
Dashboard aggregation business logic.
"""

from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import desc, func
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.user import User
from app.schemas.dashboard import DashboardResponse, RecentTransaction


class DashboardService:
    """Service layer for dashboard summary metrics."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def _month_bounds(self, reference: date | None = None) -> tuple[date, date, date, date]:
        """
        Return (this_month_start, this_month_end, last_month_start, last_month_end).
        """
        today = reference or date.today()
        this_month_start = today.replace(day=1)
        next_month = (this_month_start.replace(day=28) + timedelta(days=4)).replace(day=1)
        this_month_end = next_month - timedelta(days=1)

        last_month_end = this_month_start - timedelta(days=1)
        last_month_start = last_month_end.replace(day=1)
        return this_month_start, this_month_end, last_month_start, last_month_end

    def _sum_in_range(self, user_id: int, start: date, end: date) -> Decimal:
        """Sum expense amounts for a user within an inclusive date range."""
        total = (
            self.db.query(func.coalesce(func.sum(Expense.amount), 0))
            .filter(
                Expense.user_id == user_id,
                Expense.expense_date >= start,
                Expense.expense_date <= end,
            )
            .scalar()
        )
        return Decimal(str(total))

    def get_dashboard(self, user: User) -> DashboardResponse:
        """Build aggregated dashboard metrics for the authenticated user."""
        user_id = user.id

        total_expenses = Decimal(
            str(
                self.db.query(func.coalesce(func.sum(Expense.amount), 0))
                .filter(Expense.user_id == user_id)
                .scalar()
            )
        )

        this_start, this_end, last_start, last_end = self._month_bounds()
        this_month_expenses = self._sum_in_range(user_id, this_start, this_end)
        last_month_expenses = self._sum_in_range(user_id, last_start, last_end)

        category_row = (
            self.db.query(
                Expense.category,
                func.sum(Expense.amount).label("total"),
            )
            .filter(Expense.user_id == user_id)
            .group_by(Expense.category)
            .order_by(desc("total"))
            .first()
        )

        highest_category = category_row.category if category_row else None
        highest_category_amount = (
            Decimal(str(category_row.total)) if category_row else Decimal("0.00")
        )

        total_transactions = (
            self.db.query(func.count(Expense.id))
            .filter(Expense.user_id == user_id)
            .scalar()
        )

        recent = (
            self.db.query(Expense)
            .filter(Expense.user_id == user_id)
            .order_by(Expense.expense_date.desc(), Expense.created_at.desc())
            .limit(5)
            .all()
        )

        return DashboardResponse(
            total_expenses=total_expenses,
            this_month_expenses=this_month_expenses,
            last_month_expenses=last_month_expenses,
            highest_spending_category=highest_category,
            highest_spending_category_amount=highest_category_amount,
            total_transactions=total_transactions or 0,
            recent_transactions=[
                RecentTransaction.model_validate(expense) for expense in recent
            ],
        )
