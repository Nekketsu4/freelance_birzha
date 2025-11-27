# mypy: ignore-errors
# flake8: noqa: E402, F401, F405
# pylint: disable=unused-import, wrong-import-position, wildcard-import, unused-wildcard-import
import asyncio
from alembic import context

import alembic_postgresql_enum
from logging.config import fileConfig

from sqlalchemy.ext.asyncio import AsyncEngine
from sqlmodel import SQLModel, create_engine
from sqlmodel.sql.sqltypes import AutoString

from source.core.config import settings

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

naming_convention = {
    "ix": "ix_%(table_name)s_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "%(table_name)s_%(constraint_name)s_ck",
    "fk": "%(table_name)s_%(column_0_name)s_fkey",
    "pk": "%(table_name)s_pk",
}

SQLModel.metadata.naming_convention = naming_convention

from source.a1_models import *
from source.users.models import User, UserRole
from source.freelancers.models import Freelancer
from source.customers.models import Customer

target_metadata = SQLModel.metadata


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    context.configure(
        url=settings.db.async_dsn,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def render_item(type_, obj, autogen_context):
    """Apply custom rendering for selected items."""

    if type_ == "type" and isinstance(obj, AutoString):
        autogen_context.imports.add("from sqlmodel.sql import sqltypes")
        return "sqltypes.%r" % obj

    return False


def do_run_migrations(connection):
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        render_item=render_item,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = AsyncEngine(create_engine(url=settings.db.async_dsn, echo=settings.db.echo, future=True))

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_migrations_online())
