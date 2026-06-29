"""
Pydantic schemas for expense CRUD operations and list filtering.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils.constants import EXPENSE_CATEGORIES, SortField, SortOrder


class ExpenseBase(BaseModel):
    """Shared expense fields for create and update operations."""

    amount: Decimal = Field(..., gt=0, decimal_places=2, max_digits=12)
    category: str = Field(..., min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=1000)
    expense_date: date

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str) -> str:
        if value not in EXPENSE_CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(EXPENSE_CATEGORIES)}")
        return value

    @field_validator("amount")
    @classmethod
    def round_amount(cls, value: Decimal) -> Decimal:
        return value.quantize(Decimal("0.01"))


class ExpenseCreate(ExpenseBase):
    """Payload for creating a new expense."""


class ExpenseUpdate(BaseModel):
    """Partial update — only provided fields are changed."""

    amount: Decimal | None = Field(default=None, gt=0, decimal_places=2, max_digits=12)
    category: str | None = Field(default=None, min_length=1, max_length=50)
    description: str | None = Field(default=None, max_length=1000)
    expense_date: date | None = None

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str | None) -> str | None:
        if value is not None and value not in EXPENSE_CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(EXPENSE_CATEGORIES)}")
        return value

    @field_validator("amount")
    @classmethod
    def round_amount(cls, value: Decimal | None) -> Decimal | None:
        if value is not None:
            return value.quantize(Decimal("0.01"))
        return value


class ExpenseResponse(BaseModel):
    """Expense record returned by the API."""

    id: int
    user_id: int
    amount: Decimal
    category: str
    description: str | None
    expense_date: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ExpenseFilterParams(BaseModel):
    """
    Query parameters for listing expenses.

    Used by the service layer to build filtered, sorted, paginated queries.
    """

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)
    search: str | None = Field(default=None, max_length=200)
    category: str | None = None
    date_from: date | None = None
    date_to: date | None = None
    min_amount: Decimal | None = Field(default=None, ge=0)
    max_amount: Decimal | None = Field(default=None, ge=0)
    sort_by: SortField = SortField.DATE
    sort_order: SortOrder = SortOrder.DESC

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str | None) -> str | None:
        if value is not None and value not in EXPENSE_CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(EXPENSE_CATEGORIES)}")
        return value

    @field_validator("max_amount")
    @classmethod
    def max_must_exceed_min(cls, value: Decimal | None, info) -> Decimal | None:
        min_amount = info.data.get("min_amount")
        if value is not None and min_amount is not None and value < min_amount:
            raise ValueError("max_amount must be greater than or equal to min_amount")
        return value


# Type alias for dependency injection in routers (Module 4)
ExpenseFilter = Annotated[ExpenseFilterParams, Field()]
