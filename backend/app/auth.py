"""
Authentication utilities: password hashing, JWT creation/validation,
and FastAPI dependencies for protected routes.
"""

from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import get_db
from app.models.user import User
from app.utils.exceptions import UnauthorizedException

settings = get_settings()

# bcrypt via Passlib for secure password storage
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Token is read from Authorization: Bearer <token>
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")


def hash_password(plain_password: str) -> str:
    """Hash a plaintext password for database storage."""
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Return True if the plaintext password matches the stored hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict[str, Any], expires_delta: timedelta | None = None) -> str:
    """
    Create a signed JWT access token.

    Args:
        data: Claims to embed (typically {"sub": user_id}).
        expires_delta: Optional custom expiry; defaults to settings value.

    Returns:
        Encoded JWT string.
    """
    to_encode = data.copy()
    expire = datetime.now(UTC) + (
        expires_delta or timedelta(minutes=settings.access_token_expire_minutes)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> dict[str, Any]:
    """
    Decode and validate a JWT access token.

    Raises:
        UnauthorizedException: If the token is invalid or expired.
    """
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        return payload
    except JWTError as exc:
        raise UnauthorizedException() from exc


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    FastAPI dependency that resolves the authenticated user from a Bearer token.

    Raises:
        UnauthorizedException: If token is invalid or user no longer exists.
    """
    payload = decode_access_token(token)
    user_id = payload.get("sub")
    if user_id is None:
        raise UnauthorizedException()

    try:
        user_id_int = int(user_id)
    except (TypeError, ValueError) as exc:
        raise UnauthorizedException() from exc

    user = db.query(User).filter(User.id == user_id_int).first()
    if user is None:
        raise UnauthorizedException("User not found")
    return user


def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """
    Dependency wrapper for active users.

    Reserved for future account-status checks (suspended, unverified, etc.).
    """
    return current_user
