"""
Expense management API routes (protected).
"""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.auth import get_current_active_user
from app.models.user import User
from app.schemas.common import MessageResponse, PaginatedResponse
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseFilterParams,
    ExpenseResponse,
    ExpenseUpdate,
)
from app.services.dependencies import get_expense_service
from app.services.expense_service import ExpenseService
from app.utils.constants import EXPENSE_CATEGORIES

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.get(
    "/categories",
    response_model=list[str],
    summary="List supported expense categories",
)
def list_categories() -> list[str]:
    """Return all valid expense category values."""
    return EXPENSE_CATEGORIES


@router.get(
    "",
    response_model=PaginatedResponse[ExpenseResponse],
    summary="List expenses with filters and pagination",
)
def list_expenses(
    filters: Annotated[ExpenseFilterParams, Depends()],
    current_user: User = Depends(get_current_active_user),
    expense_service: ExpenseService = Depends(get_expense_service),
) -> PaginatedResponse[ExpenseResponse]:
    """
    Retrieve expenses for the authenticated user.

    Supports search, category/date/amount filters, sorting, and pagination.
    """
    return expense_service.list_expenses(current_user, filters)


@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse,
    summary="Get a single expense by ID",
)
def get_expense(
    expense_id: int,
    current_user: User = Depends(get_current_active_user),
    expense_service: ExpenseService = Depends(get_expense_service),
) -> ExpenseResponse:
    """Fetch one expense record (must belong to the current user)."""
    return expense_service.get_expense(current_user, expense_id)


@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new expense",
)
def create_expense(
    payload: ExpenseCreate,
    current_user: User = Depends(get_current_active_user),
    expense_service: ExpenseService = Depends(get_expense_service),
) -> ExpenseResponse:
    """Add a new expense for the authenticated user."""
    return expense_service.create_expense(current_user, payload)


@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse,
    summary="Update an existing expense",
)
def update_expense(
    expense_id: int,
    payload: ExpenseUpdate,
    current_user: User = Depends(get_current_active_user),
    expense_service: ExpenseService = Depends(get_expense_service),
) -> ExpenseResponse:
    """Update fields on an existing expense (partial update supported)."""
    return expense_service.update_expense(current_user, expense_id, payload)


@router.delete(
    "/{expense_id}",
    response_model=MessageResponse,
    summary="Delete an expense",
)
def delete_expense(
    expense_id: int,
    current_user: User = Depends(get_current_active_user),
    expense_service: ExpenseService = Depends(get_expense_service),
) -> MessageResponse:
    """Permanently remove an expense record."""
    expense_service.delete_expense(current_user, expense_id)
    return MessageResponse(message="Expense deleted successfully")
