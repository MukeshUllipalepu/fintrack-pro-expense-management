"""
User profile business logic.
"""

from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserUpdate
from app.services.auth_service import AuthService
from app.utils.exceptions import ConflictException, NotFoundException


class UserService:
    """Service layer for user profile operations."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.auth_service = AuthService(db)

    def get_by_id(self, user_id: int) -> User:
        """Fetch a user by primary key."""
        user = self.db.query(User).filter(User.id == user_id).first()
        if user is None:
            raise NotFoundException("User not found")
        return user

    def update_profile(self, user: User, data: UserUpdate) -> User:
        """
        Update the authenticated user's profile fields.

        Raises:
            ConflictException: If the new email is already taken.
        """
        if data.name is not None:
            user.name = data.name.strip()

        if data.email is not None:
            normalized_email = data.email.lower()
            if normalized_email != user.email and self.auth_service.get_user_by_email(normalized_email):
                raise ConflictException("Email already in use")
            user.email = normalized_email

        self.db.commit()
        self.db.refresh(user)
        return user
