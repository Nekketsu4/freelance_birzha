from pydantic import BaseModel, EmailStr, Field, model_validator, field_validator

from source.users.models import UserRole
from source.auth import password_validator


class BaseAuthUser(BaseModel):
    email: str


class AuthUserEmail(BaseAuthUser):
    email: str


class AuthUserCreateIn(BaseAuthUser):
    email: EmailStr
    username: str
    password: str
    password_confirm: str
    role: UserRole = Field(default=UserRole.FREELANCER)

    @field_validator("password")
    def validate_password_strength(cls, value: str):
        return password_validator.strong_password(value)

    @model_validator(mode="after")
    def validate_passwords_match(self):
        password_validator.match_password(self.password, self.password_confirm)
        return self


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
