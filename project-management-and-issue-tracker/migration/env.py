from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from src.models.user import User
from src.models.organization import Organization
from src.models.organization_members import OrganizationMember
from src.models.project import Project
from src.models.project_member import ProjectMember
from src.models.workspace import WorkSpace 
from src.models.issues import Issue
from src.models.issue_histrory import IssueHistory
from src.models.sprint import Sprint
from src.models.isuue_lables import     IssueLabel
from src.models.board import Board
from src.models.board_column import BoardColumn
from src.models.labels import Labels
from src.models.isuue_lables import IssueLabel
from src.models.comments import Comment
from src.models.attachments import Attachment
from src.models.issue_link import IssueLink


from src.db.base import Base
from src.core.settings import settings

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config
config.set_main_option("sqlalchemy.url", settings.get_db_url())

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
