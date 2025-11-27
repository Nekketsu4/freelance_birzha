from source.core.base_repository import IRepository, SQLAlchemyRepository

from .models import User


class IUserRepository(IRepository[User]):
    pass


class SQLAlchemyUsersRepository(SQLAlchemyRepository):
    model = User
