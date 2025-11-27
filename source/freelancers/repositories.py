from source.core.base_repository import IRepository, SQLAlchemyRepository

from .models import Freelancer


class IFreelancersRepository(IRepository[Freelancer]):
    pass


class SQLAlchemyFreelancersRepository(SQLAlchemyRepository):
    model = Freelancer
