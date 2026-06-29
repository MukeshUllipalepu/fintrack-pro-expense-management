"""
Expense CRUD business logic with filtering, sorting, and pagination.
"""

import math
from decimal import Decimal

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.user import User
from app.schemas.common import PaginatedResponse
from app.schemas.expense import ExpenseCreate, ExpenseFilterParams, ExpenseResponse, ExpenseUpdate
from app.utils.constants import SortField, SortOrder
from app.utils.exceptions import NotFoundException


class ExpenseService:
    """Service layer for expense management operations."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def _base_query(self, user_id: int):
        """Return a query scoped to the authenticated user's expenses."""
        return self.db.query(Expense).filter(Expense.user_id == user_id)

    def _apply_filters(self, query, filters: ExpenseFilterParams):
        """Apply search, category, date, and amount filters to a query."""
        if filters.search:
            term = f"%{filters.search.strip()}%"
            query = query.filter(
                or_(
                    Expense.description.ilike(term),
                    Expense.category.ilike(term),
                )
            )

        if filters.category:
            query = query.filter(Expense.category == filters.category)

        if filters.date_from:
            query = query.filter(Expense.expense_date >= filters.date_from)

        if filters.date_to:
            query = query.filter(Expense.expense_date <= filters.date_to)

        if filters.min_amount is not None:
            query = query.filter(Expense.amount >= filters.min_amount)

        if filters.max_amount is not None:
            query = query.filter(Expense.amount <= filters.max_amount)

        return query

    def _apply_sort(self, query, filters: ExpenseFilterParams):
        """Apply sort field and direction."""
        sort_column = (
            Expense.expense_date if filters.sort_by == SortField.DATE else Expense.amount
        )
        if filters.sort_order == SortOrder.DESC:
            return query.order_by(sort_column.desc(), Expense.id.desc())
        return query.order_by(sort_column.asc(), Expense.id.asc())

    def list_expenses(
        self,
        user: User,
        filters: ExpenseFilterParams,
    ) -> PaginatedResponse[ExpenseResponse]:
        """
        Return a paginated, filtered, sorted list of the user's expenses.
        """
        query = self._apply_filters(self._base_query(user.id), filters)
        total = query.count()

        query = self._apply_sort(query, filters)
        offset = (filters.page - 1) * filters.page_size
        expenses = query.offset(offset).limit(filters.page_size).all()

        total_pages = math.ceil(total / filters.page_size) if total > 0 else 0

        return PaginatedResponse[ExpenseResponse](
            items=[ExpenseResponse.model_validate(e) for e in expenses],
            total=total,
            page=filters.page,
            page_size=filters.page_size,
            total_pages=total_pages,
        )

    def get_expense(self, user: User, expense_id: int) -> Expense:
        """
        Fetch a single expense owned by the user.

        Raises:
            NotFoundException: If the expense does not exist or belongs to another user.
        """
        expense = (
            self._base_query(user.id).filter(Expense.id == expense_id).first()
        )
        if expense is None:
            raise NotFoundException("Expense not found")
        return expense

    def create_expense(self, user: User, data: ExpenseCreate) -> Expense:
        """Create a new expense for the authenticated user."""
        expense = Expense(
            user_id=user.id,
            amount=Decimal(str(data.amount)),
            category=data.category,
            description=data.description,
            expense_date=data.expense_date,
        )
        self.db.add(expense)
        self.db.commit()
        self.db.refresh(expense)
        return expense

    def update_expense(self, user: User, expense_id: int, data: ExpenseUpdate) -> Expense:
        """
        Partially update an existing expense.

        Raises:
            NotFoundException: If the expense does not exist or belongs to another user.
        """
        expense = self.get_expense(user, expense_id)
        update_data = data.model_dump(exclude_unset=True)

        if not update_data:
            return expense

        for field, value in update_data.items():
            if field == "amount" and value is not None:
                value = Decimal(str(value))
            setattr(expense, field, value)

        self.db.commit()
        self.db.refresh(expense)
        return expense

    def delete_expense(self, user: User, expense_id: int) -> None:
        """
        Permanently delete an expense.

        Raises:
            NotFoundException: If the expense does not exist or belongs to another user.
        """
        expense = self.get_expense(user, expense_id)
        self.db.delete(expense)
        self.db.commit()
