"""
Authentication API routes: register, login, and logout.
"""

from fastapi import APIRouter, Depends, status

from app.auth import create_access_token
from app.models.user import User
from app.schemas.common import MessageResponse, TokenResponse
from app.schemas.user import UserLogin, UserRegister, UserResponse
from app.services.auth_service import AuthService
from app.services.dependencies import get_auth_service

router = APIRouter(tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(
    payload: UserRegister,
    auth_service: AuthService = Depends(get_auth_service),
) -> User:
    """Create a new account with a hashed password."""
    return auth_service.register(payload)


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login and receive a JWT access token",
)
def login(
    credentials: UserLogin,
    auth_service: AuthService = Depends(get_auth_service),
) -> TokenResponse:
    """Authenticate with email/password and return a bearer token."""
    user = auth_service.authenticate(credentials.email, credentials.password)
    access_token = create_access_token(data={"sub": str(user.id)})
    return TokenResponse(access_token=access_token)


@router.post(
    "/logout",
    response_model=MessageResponse,
    summary="Logout (client-side token discard)",
)
def logout() -> MessageResponse:
    """
    Acknowledge logout.

    JWT is stateless — the client must delete the stored token.
    """
    return MessageResponse(message="Successfully logged out")
