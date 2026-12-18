
from flask import Flask

from app.config import config_map
from app.database import init_db
from app.assets import asset_bp
from app.assets import routes
from app.errors import register_error_handlers
from app.logging_setup import setup_logging


def create_app(config_name):
    app = Flask(__name__)

    if config_name not in config_map:
        raise ValueError(f"Invalid configuration: {config_name}")

    app.config.from_object(config_map[config_name])

    if not app.config.get("DATABASE_URL"):
        raise RuntimeError("DATABASE_URL is not configured")

    if not app.config.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY is not configured")

    # Configure application logging
    setup_logging(app)

    # Initialize database connection
    init_db(app)

    # Register asset routes
    app.register_blueprint(asset_bp, url_prefix="/api/assets")

    # Register global error handlers
    register_error_handlers(app)

    return app
