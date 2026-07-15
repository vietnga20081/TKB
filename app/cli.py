"""
CLI command để tạo tài khoản đầu tiên (thường là Admin).
Dự án không có trang đăng ký công khai (Admin tạo tài khoản Giáo viên/Phụ huynh
ở các Phase quản lý sau này), nên cần lệnh này để có tài khoản đăng nhập đầu tiên.

Sử dụng:
    flask create-admin
"""
import click
from flask import Flask

from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository


def register_cli(app: Flask) -> None:
    @app.cli.command("create-admin")
    @click.option("--full-name", prompt="Họ và tên")
    @click.option("--email", prompt="Email")
    @click.option(
        "--password",
        prompt="Mật khẩu",
        hide_input=True,
        confirmation_prompt="Nhập lại mật khẩu",
    )
    def create_admin(full_name: str, email: str, password: str):
        """Tạo tài khoản Admin đầu tiên."""
        repo = UserRepository()
        if repo.get_by_email(email):
            click.echo(click.style(f"Email {email} đã tồn tại.", fg="red"))
            return

        if len(password) < 6:
            click.echo(click.style("Mật khẩu phải có ít nhất 6 ký tự.", fg="red"))
            return

        user = User(full_name=full_name.strip(), email=email.strip(), role=UserRole.ADMIN)
        user.set_password(password)
        repo.save(user)
        click.echo(click.style(f"Đã tạo tài khoản Admin: {email}", fg="green"))
