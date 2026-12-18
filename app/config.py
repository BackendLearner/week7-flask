
import os

from dotenv import load_dotenv

load_dotenv()


class DevelopmentConfig:
    DEBUG = True
    TESTING = False

    SECRET_KEY = os.getenv("SECRET_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL")

    SQLALCHEMY_ECHO = True


class TestingConfig:
    DEBUG = False
    TESTING = True

    SECRET_KEY = os.getenv("TEST_SECRET_KEY", "testing-secret-key")
    DATABASE_URL = os.getenv("TEST_DATABASE_URL")

    SQLALCHEMY_ECHO = False


class ProductionConfig:
    DEBUG = False
    TESTING = False

    SECRET_KEY = os.getenv("SECRET_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL")

    SQLALCHEMY_ECHO = False


config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
