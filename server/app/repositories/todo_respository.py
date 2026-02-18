from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models.todo import Todo
from sqlalchemy import func

class TodoRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, todo: Todo) -> Todo:
        self.db.add(todo)
        return todo

    async def get_by_id(self, todo_id: int) -> Todo | None:
        result = await self.db.execute(
            select(Todo).where(Todo.id == todo_id)
        )
        return result.scalar_one_or_none()

    async def list_by_user(
        self,
        user_id: int,
        skip: int,
        limit: int,
        include_inactive: bool = False,
    ) -> list[Todo]:

        stmt = (
            select(Todo)
            .where(Todo.user_id == user_id)
            .order_by(Todo.created_at.desc())
            .offset(skip)
            .limit(limit)
        )

        if not include_inactive:
            stmt = stmt.where(Todo.is_active == True)

        result = await self.db.execute(stmt)
        return result.scalars().all()

    async def count_by_user(self, user_id: int,include_inactive: bool=False) -> int:
        stmt = select(func.count()).where(Todo.user_id == user_id)

        if not include_inactive:
            stmt = stmt.where(Todo.is_active == True)
        
        result = await self.db.execute(stmt)
        return result.scalar_one()
        todo.is_active = True
        return todo