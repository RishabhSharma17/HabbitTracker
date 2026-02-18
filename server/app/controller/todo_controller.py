from datetime import date, datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.todo_respository import TodoRepository
from app.repositories.todo_activity_repository import TodoActivityRepository
from app.services.todo_service import TodoService
from app.db.models.todo import TodoType


class TodoController:

    async def create_todo(
        self,
        db: AsyncSession,
        user_id: int,
        title: str,
        todo_type: TodoType,
        description: str | None = None,
        expires_at: datetime | None = None,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)

        service = TodoService(
            todo_repo=todo_repo,
            activity_repo=activity_repo,
        )

        return await service.create_todo(
            user_id=user_id,
            title=title,
            todo_type=todo_type,
            description=description,
            expires_at=expires_at,
        )

    async def update_todo(
        self,
        db: AsyncSession,
        user_id: int,
        todo_id: int,
        title: str|None=None,
        description: str | None = None,
        expires_at: datetime | None = None,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)

        service = TodoService(todo_repo=todo_repo,activity_repo=activity_repo)

        return await service.update_todo(
            user_id=user_id,
            todo_id=todo_id,
            title=title,
            description=description,
            expires_at=expires_at,
        )
    
    async def list_todos(
        self,
        db: AsyncSession,
        user_id: int,
        skip: int = 0,
        limit: int = 10,
        is_active: bool = False,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)
        service = TodoService(todo_repo=todo_repo,activity_repo=activity_repo)

        return await service.list_user_todos(
            user_id=user_id,
            skip=skip,
            limit=limit,
            include_inactive=is_active,
        )

    async def list_todo_activity(
        self,
        todo_id: int,
        db: AsyncSession,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)
        service = TodoService(todo_repo=todo_repo,activity_repo=activity_repo)

        return await service.list_todo_activity(
            todo_id=todo_id,
        )
    
    async def list_activity_by_date(
        self,
        user_id: int,
        activity_date: date,
        db: AsyncSession,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)
        service = TodoService(todo_repo=todo_repo,activity_repo=activity_repo)

        return await service.list_activity_by_date(
            user_id=user_id,
            activity_date=activity_date,
        )

    async def deactivate_todo(
        self,
        db: AsyncSession,
        user_id: int,
        todo_id: int
    ) :
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)

        service = TodoService(todo_repo=todo_repo,activity_repo=activity_repo)

        return await service.deactivate_todo(
            user_id=user_id,
            todo_id=todo_id,
        )

    async def complete_todo(
        self,
        db: AsyncSession,
        user_id: int,
        todo_id: int,
        activity_date: date,
    ):
        todo_repo = TodoRepository(db)
        activity_repo = TodoActivityRepository(db)

        service = TodoService(
            todo_repo=todo_repo,
            activity_repo=activity_repo,
        )

        return await service.complete_todo(
            user_id=user_id,
            todo_id=todo_id,
            activity_date=activity_date,
        )
