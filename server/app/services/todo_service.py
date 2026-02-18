from app.schemas.todo import TodoResponse, PaginationResponse
from datetime import date
from app.repositories.todo_respository import TodoRepository
from app.repositories.todo_activity_repository import TodoActivityRepository
from app.db.models.todo import Todo, TodoType
from app.db.models.todo_activity import TodoActivity
from app.core.execptions import (
    TodoNotFoundError,
    TodoPermissionError,
    TodoInactiveError,
    TodoExpiredError,
    TodoAlreadyCompletedError,
    InvalidTodoConfigurationError,
)


class TodoService:
    def __init__(
        self,
        todo_repo: TodoRepository,
        activity_repo: TodoActivityRepository,
    ):
        self.todo_repo = todo_repo
        self.activity_repo = activity_repo

    async def create_todo(
        self,
        user_id: int,
        title: str,
        todo_type: TodoType,
        description: str | None = None,
        expires_at: date | None = None,
    ) -> TodoResponse:

        if todo_type == TodoType.Time_Limited and not expires_at:
            raise InvalidTodoConfigurationError(
                "Time limited todo must have an expiration date"
            )

        todo = Todo(
            user_id=user_id,
            title=title,
            description=description,
            type=todo_type,
            expires_at=expires_at,
        )

        await self.todo_repo.create(todo)
        await self.todo_repo.db.commit()
        await self.todo_repo.db.refresh(todo)

        return todo

    async def list_user_todos(
        self,
        user_id: int,
        skip: int = 0,
        limit: int = 10,
        is_active: bool = False
    ) -> PaginationResponse:
        if skip<0:
            raise ValueError("Skip cannot be negative")

        if limit<0 or limit>100:
            raise ValueError("Limit must be between 0 and 100")

        result = await self.todo_repo.list_by_user(
            user_id=user_id,
            skip=skip,
            limit=limit,
            include_inactive=is_active,
        )

        total = await self.todo_repo.count_by_user(
            user_id=user_id,
            include_inactive=is_active,
        )

        return {
            "items": result,
            "total": total,
            "skip": skip,
            "limit": limit,
        }

    async def list_todo_activity(
        self,
        user_id: int,
        todo_id: int,
    ):
        todo = await self.todo_repo.get_by_id(todo_id)

        if not todo:
            raise TodoNotFoundError("Todo not found")

        if todo.user_id != user_id:
            raise TodoPermissionError("Not authorized")

        return await self.activity_repo.list_by_todo(todo_id)

    async def list_activity_by_date(
        self,
        user_id: int,
        activity_date: date,
    ):
        return await self.activity_repo.list_by_user_and_date(
            user_id=user_id,
            activity_date=activity_date,
        )

    async def update_todo(
        self,
        user_id: int,
        todo_id: int,
        title: str | None,
        description: str | None,
        expires_at: date | None,
    ) -> TodoResponse:
        todo = await self.todo_repo.get_by_id(todo_id)

        if not todo:
            raise TodoNotFoundError("Todo not found")

        if todo.user_id != user_id:
            raise TodoPermissionError("Not authorized")

        if not todo.is_active:
            raise TodoInactiveError("Todo is inactive")

        if title is not None:
            todo.title = title
        
        if description is not None:
            todo.description = description

        if expires_at is not None:
            todo.expires_at = expires_at

        await self.todo_repo.db.commit()
        await self.todo_repo.db.refresh(todo)

        return todo
    
    async def deactivate_todo(
        self,
        user_id: int,
        todo_id: int
    ) -> TodoResponse:
        todo = await self.todo_repo.get_by_id(todo_id)

        if not todo:
            raise TodoNotFoundError("Todo not found")
        if todo.user_id != user_id:
            raise TodoPermissionError("Not authorized")
        if not todo.is_active:
            return todo
        
        todo.is_active = False
        await self.todo_repo.db.commit()
        await self.todo_repo.db.refresh(todo)
        return todo

    async def complete_todo(
        self,
        user_id: int,
        todo_id: int,
        activity_date: date,
    ) -> TodoActivity:

        todo = await self.todo_repo.get_by_id(todo_id)

        if not todo:
            raise TodoNotFoundError("Todo not found")

        if todo.user_id != user_id:
            raise TodoPermissionError("Not authorized")

        if not todo.is_active:
            raise TodoInactiveError("Todo is inactive")

        if (
            todo.type == TodoType.Time_Limited
            and todo.expires_at
            and todo.expires_at < activity_date
        ):
            raise TodoExpiredError("Todo has expired")

        if todo.type == TodoType.Daily:
            existing = await self.activity_repo.get_by_todo_and_date(
                todo_id=todo_id,
                activity_date=activity_date,
            )
            if existing:
                raise TodoAlreadyCompletedError(
                    "Todo already completed today"
                )

        activity = TodoActivity(
            todo_id=todo_id,
            user_id=user_id,
            is_completed=True,
            activity_date=activity_date,
        )

        await self.activity_repo.create(activity)
        await self.activity_repo.db.commit()
        await self.activity_repo.db.refresh(activity)

        return activity
