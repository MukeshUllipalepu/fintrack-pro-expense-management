"""
Authentication business logic: registration, login, and credential validation.

Keeps routers thin by centralizing user-creation and authentication rules.
"""

from sqlalchemy.orm import Session

from app.auth import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserRegister
from app.utils.exceptions import ConflictException, UnauthorizedException


class AuthService:
    """Service layer for user registration and authentication."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def get_user_by_email(self, email: str) -> User | None:
        """Look up a user by email (case-insensitive)."""
        return self.db.query(User).filter(User.email == email.lower()).first()

    def register(self, data: UserRegister) -> User:
        """
        Create a new user with a hashed password.

        Raises:
            ConflictException: If the email is already registered.
        """
        if self.get_user_by_email(data.email):
            raise ConflictException("Email already registered")

        user = User(
            name=data.name.strip(),
            email=data.email.lower(),
            password=hash_password(data.password),
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def authenticate(self, email: str, password: str) -> User:
        """
        Validate credentials and return the matching user.

        Raises:
            UnauthorizedException: If email or password is incorrect.
        """
        user = self.get_user_by_email(email)
        if user is None or not verify_password(password, user.password):
            raise UnauthorizedException("Invalid email or password")
        return user
