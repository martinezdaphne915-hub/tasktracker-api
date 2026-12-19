"""TaskTracker API - application factory."""

from importlib.metadata import PackageNotFoundError, version

from flask import Flask

from app.tasks import bp as tasks_bp

try:
    APP_VERSION = version("tasktracker-api")
except PackageNotFoundError:
    APP_VERSION = "0.0.0.dev0"


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(config or {})
    app.register_blueprint(tasks_bp)

    @app.get("/health")
    def health():
        return {
            "status": "ok",
            "version": app.config.get("VERSION", APP_VERSION),
        }

    return app
