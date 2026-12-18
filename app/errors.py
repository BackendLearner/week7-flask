
import logging

from flask import jsonify, g
from pydantic import ValidationError
from werkzeug.exceptions import HTTPException
from flask import current_app


class APIError(Exception):
    def __init__(self, message, status_code=500):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class NotFoundError(APIError):
    def __init__(self, message="Asset not found"):
        super().__init__(message, status_code=404)


class ConflictError(APIError):
    def __init__(self, message="Asset conflicts with existing data"):
        super().__init__(message, status_code=409)


def register_error_handlers(app):

    @app.errorhandler(APIError)
    def handle_api_error(error):
        return jsonify({
            "error": {
                "message": error.message,
                "status": error.status_code,
                "request_id": getattr(g, "request_id", None),
            }
        }), error.status_code

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        details = [
            {
                "field": ".".join(str(part) for part in item["loc"]),
                "message": item["msg"],
            }
            for item in error.errors()
        ]

        return jsonify({
            "error": {
                "message": "Validation failed",
                "status": 422,
                "details": details,
                "request_id": getattr(g, "request_id", None),
            }
        }), 422

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        return jsonify({
            "error": {
                "message": error.description,
                "status": error.code,
                "request_id": getattr(g, "request_id", None),
            }
        }), error.code

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        current_app.logger.exception("Unexpected application error")

        return jsonify({
            "error": {
                "message": "Internal server error",
                "status": 500,
                "request_id": getattr(g, "request_id", None),
            }
        }), 500
