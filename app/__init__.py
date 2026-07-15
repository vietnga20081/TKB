"""
Application factory cho Website Thời Khóa Biểu.

Kiến trúc: Blueprint + Service + Repository.
Phase 0: chỉ khởi tạo hạ tầng (DB, Login, Blueprint, layout, dashboard mặc định).
"""
from flask import Flask, render_template

from config import get_config
from app.extensions import db, migrate, login_manager, csrf


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(get_config(config_name))

    _init_extensions(app)
    _register_blueprints(app)
    _register_error_handlers(app)
    _register_template_context(app)

    from app.cli import register_cli
    register_cli(app)

    return app


def _init_extensions(app: Flask) -> None:
    db.init_app(app)
    migrate.init_app(app, db)

    login_manager.init_app(app)
    from app import models  # noqa: F401  (đăng ký user_loader + models cho Alembic)
    csrf.init_app(app)
    login_manager.login_view = "auth.login"  # Blueprint auth sẽ được tạo ở Phase 1
    login_manager.login_message = "Vui lòng đăng nhập để tiếp tục."
    login_manager.login_message_category = "warning"


def _register_blueprints(app: Flask) -> None:
    from app.blueprints.dashboard import dashboard_bp
    from app.blueprints.auth import auth_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auth_bp)


def _register_error_handlers(app: Flask) -> None:
    # Trang lỗi 404/500 chi tiết sẽ hoàn thiện ở Phase 11.
    # Ở Phase 0 chỉ đăng ký fallback đơn giản để tránh traceback thô khi demo.
    @app.errorhandler(403)
    def handle_403(error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def handle_404(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def handle_500(error):
        return render_template("errors/500.html"), 500


def _register_template_context(app: Flask) -> None:
    @app.context_processor
    def inject_site_settings():
        # Cài đặt tên website / logo động sẽ được nạp từ DB ở Phase 10.
        return {
            "site_name": app.config.get("SITE_NAME", "Thời Khóa Biểu"),
        }
