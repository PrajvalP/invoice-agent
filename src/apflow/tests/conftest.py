import os

# Use the TEST database. Must run before apflow is imported (settings load on import)
os.environ["DATABASE_URL"] = "postgresql+psycopg://apflow:apflow@localhost:5432/apflow_test"

from collections.abc import Iterator  # noqa: E402

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from apflow.db import engine, get_db  # noqa: E402
from apflow.main import app  # noqa: E402


# Once per test run: build the schema with the real migrations (so they get tested too)
@pytest.fixture(scope="session", autouse=True)
def migrated_database():
    cfg = Config("alembic.ini")
    command.downgrade(cfg, "base")
    command.upgrade(cfg, "head")


# Per test: everything runs in one transaction that is rolled back at the end,
# so every test starts with an empty database
@pytest.fixture
def client() -> Iterator[TestClient]:
    connection = engine.connect()
    transaction = connection.begin()
    # create_savepoint: the app's db.commit() only commits a savepoint inside our transaction
    session = Session(bind=connection, join_transaction_mode="create_savepoint")

    app.dependency_overrides[get_db] = lambda: session  # the app uses our session
    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    session.close()
    transaction.rollback()  # undo everything this test did
    connection.close()