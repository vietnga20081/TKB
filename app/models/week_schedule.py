"""
Model Thời khóa biểu theo tuần (nền tảng).

Mỗi bản ghi = 1 lịch tuần của 1 lớp (Thứ 2 -> Chủ nhật), dùng để Dashboard
(Phase 2) đếm "Tổng thời khóa biểu" và hiển thị "Lịch tuần". Chi tiết từng ô
(Tiêu đề/Nội dung/Ghi chú/Icon theo từng thứ) + chức năng Clone tuần sẽ được
xây dựng đầy đủ ở Phase 5 — không lặp lại ở đây.
"""
from app.extensions import db
from app.models.base import TimestampMixin


class WeekSchedule(TimestampMixin, db.Model):
    __tablename__ = "week_schedules"
    __table_args__ = (
        db.UniqueConstraint("class_id", "week_start_date", name="uq_class_week"),
    )

    id = db.Column(db.Integer, primary_key=True)
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"), nullable=False, index=True)
    week_start_date = db.Column(db.Date, nullable=False, index=True)  # luôn là ngày Thứ 2

    class_room = db.relationship("ClassRoom", foreign_keys=[class_id])
