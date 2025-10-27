from __future__ import annotations

import os
from pathlib import Path

import yaml
from flask import Flask

# Default environment to development
FLASK_ENV = os.getenv("FLASK_ENV", "development")


def _config_path() -> Path:
    return Path(__file__).resolve().parent / "config.yml"


def get_config() -> dict:
    with _config_path().open("r", encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file) or {}
    try:
        return config[FLASK_ENV]
    except KeyError as exc:
        available = ", ".join(sorted(config.keys()))
        raise RuntimeError(
            f"Unknown FLASK_ENV '{FLASK_ENV}'. Available environments: {available}"
        ) from exc


def create_app() -> Flask:
    config = get_config()
    app = Flask(__name__)

    # Promote environment configuration to Flask config
    app.config.from_mapping(
        {k.upper(): v for k, v in config.get("flask", {}).get("environment", {}).items()}
    )
    app.config["APP_CONFIG"] = config

    # Routes
    from .routes import index, upload

    app.register_blueprint(index.index_blueprint, url_prefix="/")
    app.register_blueprint(upload.upload_blueprint, url_prefix="/upload")

    return app
