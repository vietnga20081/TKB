from flask import render_template
from flask_login import current_user, login_required

from app.blueprints.dashboard import dashboard_bp
from app.models.user import UserRole
from app.services.dashboard_service import DashboardService

dashboard_service = DashboardService()


@dashboard_bp.route("/")
@login_required
def index():
    if current_user.role == UserRole.ADMIN:
        stats = dashboard_service.admin_stats()
        return render_template(
            "dashboard/admin.html", page_title="Dashboard", stats=stats
        )

    if current_user.role == UserRole.TEACHER:
        data = dashboard_service.teacher_stats(current_user)
        return render_template(
            "dashboard/teacher.html", page_title="Dashboard", **data
        )

    # Mặc định còn lại là Phụ huynh
    data = dashboard_service.parent_stats(current_user)
    return render_template("dashboard/parent.html", page_title="Dashboard", **data)
