from sqlalchemy import ForeignKey,Date,DateTime,UniqueConstraint,Index, func
from sqlalchemy.orm import Mapped,mapped_column
from app.db.base import Base
from datetime import datetime,date

class TodoActivity(Base):
    __tablename__ = "todo_activities"

    __table_args__ = (
        UniqueConstraint(
            "todo_id",
            "activity_date",
            name="uq_todo_daily_activity",
        ),
        Index(
            "ix_activity_user_date",
            "user_id",
            "activity_date",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    todo_id: Mapped[int] = mapped_column(ForeignKey("todos.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    is_completed: Mapped[bool] = mapped_column(default=False)
    activity_date:Mapped[date] = mapped_column(Date,nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False,server_default=func.now())