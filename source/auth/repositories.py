from source.core.base_repository import IRepository, SQLAlchemyRepository

from source.users.models import User


class IAuthUserRepository(IRepository[User]):
    pass


class SQLAlchemyAuthUserRepository(SQLAlchemyRepository):
    model = User
