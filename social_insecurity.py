# poetry run flask --debug run

# social_insecurity/__init__.py
from pathlib import Path
from flask import Flask
from flask_talisman import Talisman

# Your database factory import stays the same
from social_insecurity import sqlite

def create_app():
    app = Flask(__name__, instance_relative_config=True)

    # Ensure instance/uploads directory exists (for images)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    upload_dir = Path(app.instance_path) / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    app.config["UPLOADS_FOLDER_PATH"] = "uploads"

    # ---- Security: Protect session cookies (helps reduce XSS impact) ----
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=False  # Set to True *only* when HTTPS is enabled
    )

    # ---- Security: Content Security Policy (blocks injected scripts/styles) ----
    csp = {
        "default-src": ["'self'"],
        "img-src": ["'self'", "data:"],
        "script-src": ["'self'", "https://cdn.jsdelivr.net"],
        "style-src": [
            "'self'",
            "https://cdn.jsdelivr.net",
            "https://maxcdn.bootstrapcdn.com",
        ],
        "font-src": [
            "'self'",
            "https://cdn.jsdelivr.net",
            "https://maxcdn.bootstrapcdn.com",
            "data:",
        ],
        "object-src": ["'none'"],
        "base-uri": ["'self'"],
        "frame-ancestors": ["'none'"],
    }

    # During local development (HTTP), force_https must be False
    # When you switch to HTTPS, set force_https=True
    Talisman(app, content_security_policy=csp, force_https=False)

    # ---- Register routes (unchanged) ----
    import social_insecurity.routes
    

    return app
