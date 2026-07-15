"""
Model Lớp học (nền tảng).

Các trường khớp với đặc tả Phase 3 (Tên, Mô tả, Màu, Giáo viên) để Dashboard
(Phase 2) đếm được số liệu thật. CRUD đầy đủ (thêm/sửa/xoá, phân trang, tìm
kiếm) sẽ được xây dựng ở Phase 3 — không lặp lại ở đây.
"""
from app.extensions import db
from app.models.base import TimestampMixin


class ClassRoom(TimestampMixin, db.Model):
    __tablename__ = "classes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    color = db.Column(db.String(7), nullable=False, default="#1ABB9C")  # mã hex
    teacher_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True, index=True)

    teacher = db.relationship("User", foreign_keys=[teacher_id])

    def __repr__(self) -> str:
        return f"<ClassRoom {self.name}>"
