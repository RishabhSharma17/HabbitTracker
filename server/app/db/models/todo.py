from sqlalchemy import Nullable
from sqlalchemy import String,Enum,ForeignKey,DateTime,Index,func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
from datetime import datetime
import enum

class TodoType(enum.Enum):
    Daily: str = "Daily"
    Time_Limited: str = "Time_Limited"
    Unlimited: str = "Unlimited"

class Todo(Base):
    __tablename__ = "todos"

    __table_args__ = (
        Index("ix_todo_user_id", "user_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    type: Mapped[TodoType] = mapped_column(Enum(TodoType,name="todo_type",native_enum=True),nullable=False)
    title: Mapped[str] = mapped_column(String(255),nullable=False)
    description: Mapped[str] = mapped_column(String(255),nullable=True)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())