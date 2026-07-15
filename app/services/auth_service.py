"""
Service layer: chứa business logic cho Authentication.
Route (Blueprint) chỉ gọi Service, không truy vấn DB trực tiếp.
"""
from typing import Optional, Tuple

from app.models.user import User
from app.repositories.user_repository import UserRepository

MIN_PASSWORD_LENGTH = 6


class AuthService:
    def __init__(self, user_repository: UserRepository | None = None):
        self.user_repository = user_repository or UserRepository()

    def authenticate(self, email: str, password: str) -> Tuple[Optional[User], Optional[str]]:
        """
        Trả về (user, error_message).
        Không phân biệt rõ "sai email" hay "sai mật khẩu" trong thông báo để tránh dò tài khoản.
        """
        user = self.user_repository.get_by_email(email)
        if user is None or not user.check_password(password):
            return None, "Email hoặc mật khẩu không đúng."
        if not user.is_active_account:
            return None, "Tài khoản đã bị khoá. Vui lòng liên hệ quản trị viên."
        return user, None

    def change_password(
        self, user: User, current_password: str, new_password: str, confirm_password: str
    ) -> Tuple[bool, str]:
        if not user.check_password(current_password):
            return False, "Mật khẩu hiện tại không đúng."
        if new_password != confirm_password:
            return False, "Mật khẩu xác nhận không khớp."
        if len(new_password) < MIN_PASSWORD_LENGTH:
            return False, f"Mật khẩu mới phải có ít nhất {MIN_PASSWORD_LENGTH} ký tự."
        if user.check_password(new_password):
            return False, "Mật khẩu mới phải khác mật khẩu hiện tại."

        user.set_password(new_password)
        self.user_repository.save(user)
        return True, "Đổi mật khẩu thành công."

    def update_profile(self, user: User, full_name: str, email: str) -> Tuple[bool, str]:
        full_name = (full_name or "").strip()
        email = (email or "").strip()

        if not full_name:
            return False, "Họ tên không được để trống."
        if not email:
            return False, "Email không được để trống."
        if self.user_repository.email_exists(email, exclude_user_id=user.id):
            return False, "Email này đã được sử dụng bởi tài khoản khác."

        user.full_name = full_name
        user.email = email
        self.user_repository.save(user)
        return True, "Cập nhật hồ sơ thành công."
