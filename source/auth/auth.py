from datetime import datetime, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt

from source.core.config import settings
from source.users.models import User
from source.auth.dependecies import AuthOnlyService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(
    auth_service: AuthOnlyService,
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    Getting current user by token
    args:
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
        token: (Depends(oauth2_scheme)): token to extract data from jwt
    returns:
        User : return User object
    """

    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверные учетные данные для проверки подлинности",
        )
    expire = payload.get("exp")
    expire_time = datetime.fromtimestamp(int(expire), tz=timezone.utc)
    if (not expire) or (expire_time < datetime.now(timezone.utc)):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Токен истек")
    email = payload.get("sub")
    if not email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не найден ID пользователя",
        )
    user = await auth_service.get_user_by_email(email=email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь не найден",
        )

    return user


async def get_current_active_user(
    auth_service: AuthOnlyService,
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Check if user is active. If so, it provides access to endpoint resources.
    args:
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
        current_user: (Depends(get_current_user)): check if current user exists
    returns:
        User : current_user
    """
    if not auth_service.is_active_user(current_user):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Недостаточно прав!")
    return current_user


async def get_current_admin_user(
    auth_service: AuthOnlyService,
    current_user: User = Depends(get_current_user),
) -> User:
    """
    Check if user is admin. If so, it provides access to endpoint resources available only to admins.
    args:
        auth_service (AuthOnlyService): provides access to the session
         and to the methods of this service
        current_user: (Depends(get_current_user)): check if current user exists
    returns:
        User : current_user
    """
    if not auth_service.is_admin_user(current_user):

        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Недостаточно прав!")
    return current_user
