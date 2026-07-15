"""
Decorator phân quyền theo vai trò (Admin/Teacher/Parent).

Dùng cho các route cần giới hạn theo role, ví dụ:

    from app.utils.decorators import role_required
    from app.models.user import UserRole

    @dashboard_bp.route("/admin-only")
    @role_required(UserRole.ADMIN)
    def admin_only():
        ...

Ở Phase 1 chưa có trang nào bắt buộc theo role cụ thể (Dashboard mặc định mở
cho mọi user đã đăng nhập). Decorator này được chuẩn bị sẵn để các Phase sau
(3, 4, 5, 10...) áp dụng khi cần giới hạn CRUD theo vai trò.
"""
from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def role_required(*allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user.role not in allowed_roles:
                abort(403)
            return view_func(*args, **kwargs)

        return wrapped

    return decorator
