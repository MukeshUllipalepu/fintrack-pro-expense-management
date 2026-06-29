"""
FastAPI dependency factories for service-layer injection.
"""

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.auth_service import AuthService
from app.services.dashboard_service import DashboardService
from app.services.expense_service import ExpenseService
from app.services.report_service import ReportService
from app.services.user_service import UserService


def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    """Provide an AuthService bound to the request-scoped database session."""
    return AuthService(db)


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    """Provide a UserService bound to the request-scoped database session."""
    return UserService(db)


def get_expense_service(db: Session = Depends(get_db)) -> ExpenseService:
    """Provide an ExpenseService bound to the request-scoped database session."""
    return ExpenseService(db)


def get_dashboard_service(db: Session = Depends(get_db)) -> DashboardService:
    """Provide a DashboardService bound to the request-scoped database session."""
    return DashboardService(db)


def get_report_service(db: Session = Depends(get_db)) -> ReportService:
    """Provide a ReportService bound to the request-scoped database session."""
    return ReportService(db)
