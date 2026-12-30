
import os
from datetime import timedelta

from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Load environment variables from the project's .env file
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "fairattend.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Enable this in production when using HTTPS
    SESSION_COOKIE_SECURE = (
        os.environ.get("SESSION_COOKIE_SECURE", "false").lower()
        in ("true", "1", "yes")
    )

    # Limit the maximum lifetime of permanent sessions
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)

    # CSRF protection
    WTF_CSRF_ENABLED = True

    # Limit incoming request size
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
