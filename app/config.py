import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Core
    SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'eventscheduler.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask
    DEBUG = os.getenv("FLASK_DEBUG", "true").lower() == "true"
    TESTING = False

    # Session & security
    PERMANENT_SESSION_LIFETIME = timedelta(hours=6)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Feature flags (FUTURISTIC)
    ENABLE_RECOMMENDATIONS = True
    ENABLE_ANALYTICS = True
    ENABLE_AUDIT_LOGS = True

    # Business rules
    MAX_EVENT_DURATION_HOURS = 12
    MIN_EVENT_DURATION_MINUTES = 15
