"""
Model liên kết Phụ huynh <-> Lớp học (nhiều-nhiều).

Nền tảng cho Phase 4 (Quản lý phụ huynh: "Liên kết nhiều phụ huynh với nhiều
lớp") và cho Dashboard Phase 2 (Parent: "Danh sách lớp"). UI quản lý liên kết
sẽ được xây dựng ở Phase 4.
"""
from app.extensions import db
from app.models.base import TimestampMixin


class ParentClassLink(TimestampMixin, db.Model):
    __tablename__ = "parent_class_links"
    __table_args__ = (
        db.UniqueConstraint("parent_id", "class_id", name="uq_parent_class"),
    )

    id = db.Column(db.Integer, primary_key=True)
    parent_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"), nullable=False, index=True)

    parent = db.relationship("User", foreign_keys=[parent_id])
    class_room = db.relationship("ClassRoom", foreign_keys=[class_id])
