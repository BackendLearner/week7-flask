
from flask import current_app, g
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def init_db(app):
    engine = create_engine(
        app.config["DATABASE_URL"],
        echo=app.config.get("SQLALCHEMY_ECHO", False),
        pool_pre_ping=True,
    )

    app.extensions["db_engine"] = engine

    app.extensions["session_factory"] = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    app.teardown_appcontext(close_db_session)


def get_db_session():
    if "db_session" not in g:
        session_factory = current_app.extensions["session_factory"]
        g.db_session = session_factory()

    return g.db_session


def close_db_session(exception=None):
    session = g.pop("db_session", None)

    if session is not None:
        session.close()
