from alembic import context
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from backend.db import database_path

engine = create_engine(URL.create("sqlite", database=str(database_path())))
with engine.connect() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
        context.run_migrations()
