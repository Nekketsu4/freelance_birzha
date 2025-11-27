from source.core.base_repository import IRepository, SQLAlchemyRepository

from .models import Customer


class ICustomersRepository(IRepository[Customer]):
    pass


class SQLAlchemyCustomersRepository(SQLAlchemyRepository):
    model = Customer
