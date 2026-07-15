from urllib.parse import urlsplit

from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app.blueprints.auth import auth_bp
from app.blueprints.auth.forms import ChangePasswordForm, LoginForm, ProfileForm
from app.services.auth_service import AuthService

auth_service = AuthService()


def _safe_next_url(target: str | None) -> str | None:
    """Chỉ cho phép redirect nội bộ, chặn open-redirect qua tham số ?next=."""
    if not target:
        return None
    parts = urlsplit(target)
    if parts.netloc or parts.scheme:
        return None
    return target


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    form = LoginForm()
    if form.validate_on_submit():
        user, error = auth_service.authenticate(form.email.data, form.password.data)
        if error:
            flash(error, "danger")
        else:
            login_user(user, remember=form.remember.data)
            flash(f"Xin chào {user.full_name}!", "success")
            next_url = _safe_next_url(request.args.get("next"))
            return redirect(next_url or url_for("dashboard.index"))

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("Bạn đã đăng xuất.", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/change-password", methods=["GET", "POST"])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        success, message = auth_service.change_password(
            current_user,
            form.current_password.data,
            form.new_password.data,
            form.confirm_password.data,
        )
        flash(message, "success" if success else "danger")
        if success:
            return redirect(url_for("auth.profile"))

    return render_template(
        "auth/change_password.html", form=form, page_title="Đổi mật khẩu"
    )


@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    form = ProfileForm(obj=current_user)
    if form.validate_on_submit():
        success, message = auth_service.update_profile(
            current_user, form.full_name.data, form.email.data
        )
        flash(message, "success" if success else "danger")
        if success:
            return redirect(url_for("auth.profile"))

    return render_template("auth/profile.html", form=form, page_title="Hồ sơ")
