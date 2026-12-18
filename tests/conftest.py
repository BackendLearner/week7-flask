
import pytest
from sqlalchemy import text

from app import create_app


@pytest.fixture
def app():
    app = create_app("testing")
    engine = app.extensions["db_engine"]

    # Clean the test database before each test
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM payouts"))
        connection.execute(text("DELETE FROM contracts"))
        connection.execute(text("DELETE FROM assets"))
        connection.execute(text("DELETE FROM portfolios"))
        connection.execute(text("DELETE FROM companies"))

        # Create test company
        result = connection.execute(
            text("""
                INSERT INTO companies (company_name, email)
                VALUES ('Pytest Company', 'pytest@example.com')
            """)
        )

        company_id = result.lastrowid

        # Create test portfolio
        result = connection.execute(
            text("""
                INSERT INTO portfolios (company_id, portfolio_name)
                VALUES (:company_id, 'Pytest Portfolio')
            """),
            {"company_id": company_id},
        )

        app.extensions["test_portfolio_id"] = result.lastrowid

    yield app

    engine.dispose()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def portfolio_id(app):
    return app.extensions["test_portfolio_id"]
