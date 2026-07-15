"""
Repository layer: chỉ chịu trách nhiệm truy vấn/ghi dữ liệu, không chứa business logic.
Business logic (validate, hash password, quy tắc nghiệp vụ) nằm ở Service layer.
"""
from typing import Optional

from app.extensions import db
from app.models.user import User


class UserRepository:
    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        return User.query.get(user_id)

    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        return User.query.filter(db.func.lower(User.email) == email.strip().lower()).first()

    @staticmethod
    def email_exists(email: str, exclude_user_id: Optional[int] = None) -> bool:
        query = User.query.filter(db.func.lower(User.email) == email.strip().lower())
        if exclude_user_id is not None:
            query = query.filter(User.id != exclude_user_id)
        return db.session.query(query.exists()).scalar()

    @staticmethod
    def save(user: User) -> User:
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def create(**kwargs) -> User:
        user = User(**kwargs)
        db.session.add(user)
        db.session.commit()
        return user
