"""
Application-wide constants and enumerations.
"""

from enum import Enum


class ExpenseCategory(str, Enum):
    """Supported expense categories."""

    FOOD = "Food"
    TRAVEL = "Travel"
    SHOPPING = "Shopping"
    BILLS = "Bills"
    MEDICAL = "Medical"
    EDUCATION = "Education"
    ENTERTAINMENT = "Entertainment"
    OTHERS = "Others"


EXPENSE_CATEGORIES: list[str] = [category.value for category in ExpenseCategory]


class SortField(str, Enum):
    """Allowed sort fields for expense listings."""

    DATE = "date"
    AMOUNT = "amount"


class SortOrder(str, Enum):
    """Sort direction."""

    ASC = "asc"
    DESC = "desc"
