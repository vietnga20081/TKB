"""
Model User (nền tảng).

Lưu ý: Đây là model tối thiểu để Flask-Login có user_loader hoạt động ở Phase 0
(chạy được project + đăng nhập demo qua flask shell nếu cần).
Các chức năng Login/Logout/Đổi mật khẩu/Hồ sơ/Phân quyền đầy đủ (form, route,
service, repository) sẽ được xây dựng ở Phase 1 — không lặp lại ở đây.
"""
import enum

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db, login_manager
from app.models.base import TimestampMixin


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    TEACHER = "teacher"
    PARENT = "parent"


class User(UserMixin, TimestampMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(
        db.Enum(UserRole), nullable=False, default=UserRole.PARENT, index=True
    )
    is_active_account = db.Column(db.Boolean, default=True, nullable=False)

    def set_password(self, raw_password: str) -> None:
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password_hash, raw_password)

    # Flask-Login yêu cầu is_active; map sang cột is_active_account
    @property
    def is_active(self) -> bool:  # type: ignore[override]
        return self.is_active_account

    @property
    def role_label(self) -> str:
        return {
            UserRole.ADMIN: "Quản trị viên",
            UserRole.TEACHER: "Giáo viên",
            UserRole.PARENT: "Phụ huynh",
        }.get(self.role, self.role.value)

    @property
    def initials(self) -> str:
        parts = (self.full_name or "").strip().split()
        if not parts:
            return "?"
        if len(parts) == 1:
            return parts[0][0].upper()
        return (parts[0][0] + parts[-1][0]).upper()


    def __repr__(self) -> str:
        return f"<User {self.email} ({self.role.value})>"


@login_manager.user_loader
def load_user(user_id: str):
    return User.query.get(int(user_id))
