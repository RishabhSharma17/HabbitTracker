from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models.todo_activity import TodoActivity


class TodoActivityRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, activity: TodoActivity) -> TodoActivity:
        self.db.add(activity)
        return activity

    async def get_by_todo_and_date(
        self,
        todo_id: int,
        activity_date,
    ) -> TodoActivity | None:

        result = await self.db.execute(
            select(TodoActivity).where(
                TodoActivity.todo_id == todo_id,
                TodoActivity.activity_date == activity_date,
            )
        )
        return result.scalar_one_or_none()

    async def list_by_todo(
        self,
        todo_id: int
    ) :
        result = await self.db.execute(
            select(TodoActivity).where(TodoActivity.todo_id==todo_id).order_by(TodoActivity.activity_date.desc())
        )
        return result.scalars().all()

    async def list_by_user_and_date(
        self,
        user_id: int,
        activity_date,
    ) -> list[TodoActivity]:

        result = await self.db.execute(
            select(TodoActivity).where(
                TodoActivity.user_id == user_id,
                TodoActivity.activity_date == activity_date,
            )
        )
        return result.scalars().all()
