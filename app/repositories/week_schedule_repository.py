from datetime import date, timedelta
from typing import List

from app.models.week_schedule import WeekSchedule


def current_week_start(today: date | None = None) -> date:
    """Trả về ngày Thứ 2 của tuần hiện tại."""
    today = today or date.today()
    return today - timedelta(days=today.weekday())


class WeekScheduleRepository:
    @staticmethod
    def count_all() -> int:
        return WeekSchedule.query.count()

    @staticmethod
    def list_current_week_for_classes(class_ids: List[int]) -> List[WeekSchedule]:
        if not class_ids:
            return []
        return (
            WeekSchedule.query.filter(
                WeekSchedule.class_id.in_(class_ids),
                WeekSchedule.week_start_date == current_week_start(),
            )
            .all()
        )
