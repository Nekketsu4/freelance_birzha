from datetime import timedelta

from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from source.auth.security import get_password_hash, verify_password
from source.core.base_service import IService
from source.customers.models import Customer
from source.freelancers.models import Freelancer
from .schemas.dtos import AuthUserCreateIn, AuthUserEmail
from .security import create_access_token, verify_token, create_refresh_token
from source.users.models import User
from source.tasks.tasks import send_confirm_email_task

from .uow import IAuthUserUOW


class IAuthUserService(IService[User]):
    pass


class AuthUserService(IAuthUserService):
    def __init__(self, uow: IAuthUserUOW):
        self.uow = uow

    async def get_user_by_email(self, email: str):
        """
        Get user by email
        args:
            email: (str): email to extract user data
        returns:
            User | None: User if exists, None otherwise
        """
        async with self.uow as user_uow:
            user = await user_uow.auth_users.find_by_filters(
                filters={"email": email},
            )
            return user[0] if user else None

    async def get_user_by_username(self, username: str):
        """
        Get user by username
        args:
            username: (str): username to extract user data
        returns:
            User | None: User if exists, None otherwise
        """
        async with self.uow as user_uow:
            user = await user_uow.auth_users.find_by_filters(
                filters={"username": username},
            )
            return user[0] if user else None

    async def register_user(self, user_data: AuthUserCreateIn) -> dict[str, str]:
        """
        Create a new user and extract password from user_data
        to hash the password
        Args:
            user_data (AuthUserCreateIn): User data.
        Returns:
            dict: Success response
        """
        try:
            new_user_data = user_data.model_dump()
            raw_password = new_user_data.pop("password")
            new_user = User(
                **new_user_data,
                password=get_password_hash(raw_password),
            )
        except Exception as exc:
            raise ValueError(repr(exc))

        if await self.get_user_by_email(new_user.email):
            raise HTTPException(status_code=400, detail="Такая почта уже существует")
        if await self.get_user_by_username(new_user.username):
            raise HTTPException(status_code=400, detail="Такая почта уже существует")
        async with self.uow as user_uow:
            created_user = await user_uow.auth_users.add_one(instance=new_user)
            await user_uow.freelancers.add_one(Freelancer(user_id=created_user.get_id))
            await user_uow.customers.add_one(Customer(user_id=created_user.get_id))
        confirmation_token = create_access_token(
            {"sub": user_data.email, "conf": True},
            expires_delta=timedelta(hours=1),
        )
        await send_confirm_email_task(new_user.email, confirmation_token)
        return {"msg": "На вашу почту отправлено письмо для подтверждения регистрации"}

    async def confirm_email(self, token: str) -> dict[str, str]:
        """
        User confirmation registration
        args:
            token (str): token to extract data
        returns:
            dict: Success response
        """
        payload = verify_token(token)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Токен не валидный!",
            )
        email = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Email не найден")

        # извлекаем ключ conf если есть
        is_confirmed = payload.get("conf")

        # получаем юзера если есть такой в БД
        user = await self.get_user_by_email(email)
        if not is_confirmed or not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Пользователь не найден",
            )
        if user.is_confirmed:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email уже подтверждён",
            )
        user.is_confirmed = is_confirmed
        async with self.uow as user_uow:
            await user_uow.auth_users.edit_one(
                user.get_id,
                user.model_dump(exclude_unset=True),
            )
        return {"msg": "Email успешно подтверждён"}

    async def recreate_token_and_resend_confirm_email(
        self,
        user_data: AuthUserEmail,
    ):
        """
        Create a new token and resend it to confirm registration
        args:
            user_data (AuthUserEmail): user data
        returns:
            dict: Success response
        """
        user = await self.get_user_by_email(user_data.email)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Пользователь не найден")
        confirmation_token = create_access_token(
            {"sub": user_data.email, "conf": True},
            expires_delta=timedelta(hours=1),
        )
        await send_confirm_email_task(user_data.email, confirmation_token)
        return {"msg": "На вашу почту отправлено новое письмо для подтверждения регистрации"}

    async def login_user(
        self,
        form_data: OAuth2PasswordRequestForm,
    ):
        """
        User login.
        args:
            user_data: (AuthUserLoginIn): user data for login
            form_data (OAuth2PasswordRequestForm): credential
        returns:
            dict: Token response
        """
        user = await self.get_user_by_email(form_data.username)
        if not user or not verify_password(form_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Неверный email или пароль",
            )
        if not user.is_confirmed:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Профиль пользователя не подтвержден",
            )
        access_token = create_access_token({"sub": user.email})
        refresh_token = create_refresh_token({"sub": user.email})
        return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "Bearer"}

    async def refresh_token(self, token: str):
        """
        Refresh access token.
        args:
            user_data: (AuthUserLoginIn): user data for login
            form_data (OAuth2PasswordRequestForm): login form data
        returns:
            dict: Token response
        """
        payload = verify_token(token)
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Не валидный refresh token")
        user_email = payload.get("sub")
        user = await self.get_user_by_email(user_email)
        if not user or not user.is_confirmed or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Пользователь не подтвержден или не активен"
            )
        access_token = create_access_token({"sub": user.email})
        refresh_token = create_refresh_token({"sub": user.email})
        return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "Bearer"}

    async def is_active_user(self, email: AuthUserEmail) -> bool:
        """
        Check if user is active
        args:
            email: (AuthUserEmail): email to find user in DB
        returns:
            bool: True/False if user exists, False otherwise
        """
        user = await self.get_user_by_email(email)
        return user.is_active if user else False

    async def is_admin_user(self, email: str) -> bool:
        """
        Check if user is admin
        args:
            email: (AuthUserEmail): email to find user in DB
        returns:
            bool: True/False if user exists, False otherwise
        """
        user = await self.get_user_by_email(email)
        return user.is_active if user else False
