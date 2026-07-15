"""
Service layer cho Dashboard: tổng hợp số liệu theo từng vai trò.
Route chỉ gọi service này, không tự query DB.
"""
from app.models.user import User, UserRole
from app.repositories.class_repository import ClassRepository
from app.repositories.week_schedule_repository import (
    WeekScheduleRepository,
    current_week_start,
)


class DashboardService:
    def __init__(
        self,
        class_repository: ClassRepository | None = None,
        week_schedule_repository: WeekScheduleRepository | None = None,
    ):
        self.class_repository = class_repository or ClassRepository()
        self.week_schedule_repository = week_schedule_repository or WeekScheduleRepository()

    def admin_stats(self) -> dict:
        return {
            "teacher_count": User.query.filter(User.role == UserRole.TEACHER).count(),
            "parent_count": User.query.filter(User.role == UserRole.PARENT).count(),
            "class_count": self.class_repository.count_all(),
            "schedule_count": self.week_schedule_repository.count_all(),
        }

    def teacher_stats(self, teacher: User) -> dict:
        classes = self.class_repository.list_by_teacher(teacher.id)
        class_ids = [c.id for c in classes]
        week_schedules = self.week_schedule_repository.list_current_week_for_classes(class_ids)
        scheduled_class_ids = {ws.class_id for ws in week_schedules}
        return {
            "classes": classes,
            "week_start": current_week_start(),
            "scheduled_class_ids": scheduled_class_ids,
        }

    def parent_stats(self, parent: User) -> dict:
        classes = self.class_repository.list_by_parent(parent.id)
        class_ids = [c.id for c in classes]
        week_schedules = self.week_schedule_repository.list_current_week_for_classes(class_ids)
        scheduled_class_ids = {ws.class_id for ws in week_schedules}
        return {
            "classes": classes,
            "week_start": current_week_start(),
            "scheduled_class_ids": scheduled_class_ids,
        }
