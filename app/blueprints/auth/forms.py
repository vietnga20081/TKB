from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length


class LoginForm(FlaskForm):
    email = StringField(
        "Email", validators=[DataRequired(message="Vui lòng nhập email."), Email(message="Email không hợp lệ.")]
    )
    password = PasswordField("Mật khẩu", validators=[DataRequired(message="Vui lòng nhập mật khẩu.")])
    remember = BooleanField("Ghi nhớ đăng nhập", default=True)
    submit = SubmitField("Đăng nhập")


class ChangePasswordForm(FlaskForm):
    current_password = PasswordField(
        "Mật khẩu hiện tại", validators=[DataRequired(message="Vui lòng nhập mật khẩu hiện tại.")]
    )
    new_password = PasswordField(
        "Mật khẩu mới",
        validators=[
            DataRequired(message="Vui lòng nhập mật khẩu mới."),
            Length(min=6, message="Mật khẩu mới phải có ít nhất 6 ký tự."),
        ],
    )
    confirm_password = PasswordField(
        "Xác nhận mật khẩu mới",
        validators=[
            DataRequired(message="Vui lòng xác nhận mật khẩu mới."),
            EqualTo("new_password", message="Mật khẩu xác nhận không khớp."),
        ],
    )
    submit = SubmitField("Đổi mật khẩu")


class ProfileForm(FlaskForm):
    full_name = StringField(
        "Họ và tên",
        validators=[DataRequired(message="Vui lòng nhập họ tên."), Length(max=150)],
    )
    email = StringField(
        "Email", validators=[DataRequired(message="Vui lòng nhập email."), Email(message="Email không hợp lệ.")]
    )
    submit = SubmitField("Lưu thay đổi")
