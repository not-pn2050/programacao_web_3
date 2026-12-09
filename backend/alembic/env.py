from logging.config import fileConfig

from alembic import context

# A URL do banco vem do mesmo lugar que a API usa (o .env ou as variaveis do
# Render), ja convertida para o driver psycopg. Nada de URL no alembic.ini.
from app.database import URL, Base, engine

# Importar os models registra as tabelas no Base.metadata. Sem isso o
# --autogenerate acha que o banco deveria estar vazio.
from app.usuarios import models as _usuarios  # noqa: F401
from app.camisas import models as _camisas  # noqa: F401

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Gera o SQL sem conectar no banco (alembic upgrade head --sql)."""
    context.configure(
        url=URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=URL.startswith("sqlite"),
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Conecta no banco e aplica as migracoes."""
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            # O SQLite nao sabe alterar colunas: o modo batch recria a tabela.
            render_as_batch=connection.dialect.name == "sqlite",
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
