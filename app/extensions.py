"""
Khởi tạo các extension dùng chung cho toàn bộ ứng dụng.
Được init thật sự (init_app) trong app/__init__.py::create_app().
"""
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
csrf = CSRFProtect()
