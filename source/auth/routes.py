from typing import Annotated

from fastapi import APIRouter, HTTPException, status, Query, Depends
from fastapi.security import OAuth2PasswordRequestForm

from source.auth.schemas.dtos import AuthUserCreateIn, AuthUserEmail, Token
from .dependecies import AuthOnlyService


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(user_data: AuthUserCreateIn, auth_service: AuthOnlyService):
    """
    Register a new user.
    Args:
        user_data (AuthUserCreateIn): Details of the user to be registered.
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
    Returns:
        None
    """
    try:
        return await auth_service.register_user(user_data)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=repr(exc),
        )


@router.get("/confirm-email")
async def confirm(token: str, auth_service: AuthOnlyService):
    """
    Send e-mail to confirm registration
    Args:
        token (str): token string to confirm user
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
    Returns:
        None
    """
    try:
        return await auth_service.confirm_email(token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/resend-confirm-email", status_code=status.HTTP_201_CREATED)
async def resend_confirm_email(
    email: Annotated[AuthUserEmail, Query()],
    auth_service: AuthOnlyService,
):
    """
    Resend confirm email
    Args:
        email (str): email to resend a request to confirm registration
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
    Returns:
        None
    """
    try:
        return await auth_service.recreate_token_and_resend_confirm_email(email)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=Token)
async def login(
    auth_service: AuthOnlyService,
    data: OAuth2PasswordRequestForm = Depends(),
):
    """
    Login user.
    Args:
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
        data (OAuth2PasswordRequestForm): User credential.
    Returns:
        None
    """
    try:
        return await auth_service.login_user(form_data=data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/refresh-token", response_model=Token)
async def refresh(
    refresh_token: str,
    auth_service: AuthOnlyService,
):
    """
    Token access/refresh token
    Args:
        refresh_token (str): refresh token string
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
    Returns:
        None
    """
    try:
        return await auth_service.refresh_token(refresh_token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
