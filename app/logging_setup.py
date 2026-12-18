
import logging
import time
import uuid

from flask import g, request, has_request_context


class RequestIDFilter(logging.Filter):

    def filter(self, record):
        if has_request_context():
            record.request_id = getattr(g, "request_id", "-")
        else:
            record.request_id = "-"

        return True


def setup_logging(app):
    logger = app.logger
    logger.setLevel(logging.INFO)

    # Remove Flask's default logging handlers
    logger.handlers.clear()

    # Create a custom logging handler
    handler = logging.StreamHandler()
    handler.addFilter(RequestIDFilter())

    # Define the log format
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s "
        "[request_id=%(request_id)s] %(message)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.propagate = False

    @app.before_request
    def start_request():
        # Get request ID from the client or generate a new one
        g.request_id = request.headers.get(
            "X-Request-ID"
        ) or str(uuid.uuid4())

        # Record request start time
        g.start_time = time.perf_counter()

    @app.after_request
    def log_request(response):
        # Calculate request processing time in milliseconds
        duration = (
            time.perf_counter() - g.start_time
        ) * 1000

        # Add request ID to response headers
        response.headers["X-Request-ID"] = g.request_id

        # Log request details
        logger.info(
            "%s %s %s %.2fms",
            request.method,
            request.path,
            response.status_code,
            duration,
        )

        return response
