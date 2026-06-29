"""
Analytics and reporting business logic using Pandas.

Generates monthly, category, and daily reports plus CSV export.
"""

import io
from datetime import date
from decimal import Decimal
from enum import Enum

import pandas as pd
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.user import User
from app.schemas.report import (
    CategoryReportItem,
    CategoryReportResponse,
    DailyReportItem,
    DailyReportResponse,
    MonthlyReportItem,
    MonthlyReportResponse,
    ReportSummary,
)
from app.utils.exceptions import AppException


class ReportType(str, Enum):
    """Supported CSV export report types."""

    MONTHLY = "monthly"
    CATEGORY = "category"
    DAILY = "daily"
    ALL = "all"


class ReportService:
    """Service layer for Pandas-powered expense analytics."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def _load_dataframe(
        self,
        user_id: int,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> pd.DataFrame:
        """Load user expenses into a Pandas DataFrame with optional date filters."""
        query = self.db.query(Expense).filter(Expense.user_id == user_id)

        if date_from:
            query = query.filter(Expense.expense_date >= date_from)
        if date_to:
            query = query.filter(Expense.expense_date <= date_to)

        expenses = query.order_by(Expense.expense_date.asc()).all()

        if not expenses:
            return pd.DataFrame(
                columns=[
                    "id",
                    "amount",
                    "category",
                    "description",
                    "expense_date",
                    "created_at",
                ]
            )

        records = [
            {
                "id": expense.id,
                "amount": float(expense.amount),
                "category": expense.category,
                "description": expense.description or "",
                "expense_date": expense.expense_date,
                "created_at": expense.created_at,
            }
            for expense in expenses
        ]
        df = pd.DataFrame(records)
        df["expense_date"] = pd.to_datetime(df["expense_date"])
        return df

    def _build_summary(self, df: pd.DataFrame) -> ReportSummary:
        """Compute high-level statistics from an expense DataFrame."""
        if df.empty:
            return ReportSummary(
                average_monthly_spending=Decimal("0.00"),
                highest_expense=Decimal("0.00"),
                lowest_expense=Decimal("0.00"),
                total_expenses=Decimal("0.00"),
                total_transactions=0,
            )

        total = Decimal(str(round(df["amount"].sum(), 2)))
        highest = Decimal(str(round(df["amount"].max(), 2)))
        lowest = Decimal(str(round(df["amount"].min(), 2)))

        monthly_totals = (
            df.groupby([df["expense_date"].dt.year, df["expense_date"].dt.month])["amount"].sum()
        )
        average_monthly = (
            Decimal(str(round(monthly_totals.mean(), 2))) if len(monthly_totals) > 0 else Decimal("0.00")
        )

        return ReportSummary(
            average_monthly_spending=average_monthly,
            highest_expense=highest,
            lowest_expense=lowest,
            total_expenses=total,
            total_transactions=len(df),
        )

    def get_monthly_report(
        self,
        user: User,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> MonthlyReportResponse:
        """Generate a monthly expense breakdown report."""
        df = self._load_dataframe(user.id, date_from, date_to)
        summary = self._build_summary(df)

        if df.empty:
            return MonthlyReportResponse(summary=summary, monthly=[])

        working = df.copy()
        working["year"] = working["expense_date"].dt.year
        working["month"] = working["expense_date"].dt.month

        grouped = (
            working.groupby(["year", "month"])
            .agg(total_amount=("amount", "sum"), transaction_count=("amount", "count"))
            .reset_index()
            .sort_values(["year", "month"])
        )

        monthly_items = [
            MonthlyReportItem(
                year=int(row.year),
                month=int(row.month),
                month_label=date(int(row.year), int(row.month), 1).strftime("%B %Y"),
                total_amount=Decimal(str(round(row.total_amount, 2))),
                transaction_count=int(row.transaction_count),
            )
            for row in grouped.itertuples(index=False)
        ]

        return MonthlyReportResponse(summary=summary, monthly=monthly_items)

    def get_category_report(
        self,
        user: User,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> CategoryReportResponse:
        """Generate a category-wise expense breakdown report."""
        df = self._load_dataframe(user.id, date_from, date_to)
        summary = self._build_summary(df)

        if df.empty:
            return CategoryReportResponse(summary=summary, categories=[])

        grouped = (
            df.groupby("category")
            .agg(total_amount=("amount", "sum"), transaction_count=("amount", "count"))
            .reset_index()
            .sort_values("total_amount", ascending=False)
        )

        grand_total = grouped["total_amount"].sum()
        category_items = [
            CategoryReportItem(
                category=row.category,
                total_amount=Decimal(str(round(row.total_amount, 2))),
                transaction_count=int(row.transaction_count),
                percentage=Decimal(
                    str(round((row.total_amount / grand_total) * 100, 2))
                )
                if grand_total > 0
                else Decimal("0.00"),
            )
            for row in grouped.itertuples(index=False)
        ]

        return CategoryReportResponse(summary=summary, categories=category_items)

    def get_daily_report(
        self,
        user: User,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> DailyReportResponse:
        """Generate a daily expense breakdown report."""
        df = self._load_dataframe(user.id, date_from, date_to)
        summary = self._build_summary(df)

        if df.empty:
            return DailyReportResponse(summary=summary, daily=[])

        working = df.copy()
        working["expense_day"] = working["expense_date"].dt.date

        grouped = (
            working.groupby("expense_day")
            .agg(total_amount=("amount", "sum"), transaction_count=("amount", "count"))
            .reset_index()
            .rename(columns={"expense_day": "expense_date"})
            .sort_values("expense_date")
        )

        daily_items = [
            DailyReportItem(
                expense_date=row.expense_date,
                total_amount=Decimal(str(round(row.total_amount, 2))),
                transaction_count=int(row.transaction_count),
            )
            for row in grouped.itertuples(index=False)
        ]

        return DailyReportResponse(summary=summary, daily=daily_items)

    def export_csv(
        self,
        user: User,
        report_type: ReportType,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> tuple[str, str]:
        """
        Build CSV content for download.

        Returns:
            Tuple of (filename, csv_content).
        """
        df = self._load_dataframe(user.id, date_from, date_to)

        if report_type == ReportType.MONTHLY:
            report = self.get_monthly_report(user, date_from, date_to)
            export_df = pd.DataFrame([item.model_dump() for item in report.monthly])
            filename = "monthly_expense_report.csv"

        elif report_type == ReportType.CATEGORY:
            report = self.get_category_report(user, date_from, date_to)
            export_df = pd.DataFrame([item.model_dump() for item in report.categories])
            filename = "category_expense_report.csv"

        elif report_type == ReportType.DAILY:
            report = self.get_daily_report(user, date_from, date_to)
            rows = [
                {**item.model_dump(), "expense_date": item.expense_date.isoformat()}
                for item in report.daily
            ]
            export_df = pd.DataFrame(rows)
            filename = "daily_expense_report.csv"

        elif report_type == ReportType.ALL:
            if df.empty:
                export_df = df
            else:
                export_df = df.copy()
                export_df["expense_date"] = export_df["expense_date"].dt.strftime("%Y-%m-%d")
                export_df["created_at"] = pd.to_datetime(export_df["created_at"]).dt.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            filename = "all_expenses_report.csv"

        else:
            raise AppException("Invalid report type", status_code=400)

        buffer = io.StringIO()
        export_df.to_csv(buffer, index=False)
        return filename, buffer.getvalue()
