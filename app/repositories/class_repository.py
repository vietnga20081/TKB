from typing import List

from app.extensions import db
from app.models.class_room import ClassRoom
from app.models.parent_class_link import ParentClassLink


class ClassRepository:
    @staticmethod
    def count_all() -> int:
        return ClassRoom.query.count()

    @staticmethod
    def list_by_teacher(teacher_id: int) -> List[ClassRoom]:
        return (
            ClassRoom.query.filter(ClassRoom.teacher_id == teacher_id)
            .order_by(ClassRoom.name.asc())
            .all()
        )

    @staticmethod
    def list_by_parent(parent_id: int) -> List[ClassRoom]:
        return (
            ClassRoom.query.join(
                ParentClassLink, ParentClassLink.class_id == ClassRoom.id
            )
            .filter(ParentClassLink.parent_id == parent_id)
            .order_by(ClassRoom.name.asc())
            .all()
        )

    @staticmethod
    def count_by_teacher(teacher_id: int) -> int:
        return ClassRoom.query.filter(ClassRoom.teacher_id == teacher_id).count()

    @staticmethod
    def count_by_parent(parent_id: int) -> int:
        return (
            db.session.query(ParentClassLink)
            .filter(ParentClassLink.parent_id == parent_id)
            .count()
        )
