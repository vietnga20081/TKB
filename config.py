"""
Cấu hình ứng dụng, đọc từ biến môi trường (.env).
Sử dụng python-dotenv để nạp file .env khi chạy local / VPS (không dùng docker-compose env).
"""
import os
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))


def _bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class BaseConfig:
    """Cấu hình chung cho mọi môi trường."""

    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key-in-env")

    # --- MySQL / SQLAlchemy ---
    MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
    MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
    MYSQL_USER = os.getenv("MYSQL_USER", "tkb_user")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "change_me")
    MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "tkb_db")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}?charset=utf8mb4",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,   # tránh lỗi "MySQL server has gone away" trên VPS
        "pool_recycle": 280,
    }

    # --- Site settings mặc định (Phase 10 sẽ cho phép chỉnh từ DB) ---
    SITE_NAME = os.getenv("SITE_NAME", "Thời Khóa Biểu")
    TIMEZONE = os.getenv("TIMEZONE", "Asia/Ho_Chi_Minh")

    # --- Session / Login ---
    REMEMBER_COOKIE_DURATION = 60 * 60 * 24 * 14  # 14 ngày (dùng ở Phase 1)

    JSON_AS_ASCII = False


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    SQLALCHEMY_ECHO = _bool(os.getenv("SQLALCHEMY_ECHO"), default=False)


class ProductionConfig(BaseConfig):
    DEBUG = False
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_SECURE = True


class TestingConfig(BaseConfig):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "TEST_DATABASE_URL", "sqlite:///:memory:"
    )
    WTF_CSRF_ENABLED = False


_CONFIG_MAP = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}


def get_config(name: str | None = None):
    name = name or os.getenv("FLASK_ENV", "development")
    return _CONFIG_MAP.get(name, DevelopmentConfig)
