from app.schemas.todo import UpdateTodoRequest
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date, datetime
from app.db.session import get_db
from app.controller.todo_controller import TodoController
from app.db.models.todo import TodoType
from app.core.dependencies import get_current_user
from app.schemas.todo import TodoCreate,TodoResponse, UpdateTodoRequest

router = APIRouter(prefix="/todos", tags=["Todos"])

controller = TodoController()


@router.post("/",response_model=TodoResponse)
async def create_todo(
    payload: TodoCreate,
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):

    return await controller.create_todo(
        db=db,
        user_id=user.id,
        title=payload.title,
        todo_type=payload.type,
        description=payload.description,
        expires_at=payload.expires_at,
    )

@router.get("/")
async def list_user_todos(
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user),
    skip: int = 0,
    limit: int = 10,
    is_active: bool = False,
):
    return await controller.list_todos(db=db,
        user_id=user.id,
        skip=skip,
        limit=limit,
        is_active=is_active
    )

@router.get("/{todo_id}/activity")
async def list_todo_activity(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user),
):
    return await controller.list_todo_activity(
        db=db,
        todo_id=todo_id
    )

@router.get("/activity")
async def list_activity_by_date(
    activity_date: date,
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user),
):
    return await controller.list_activity_by_date(
        db=db,
        user_id=user.id,
        activity_date=activity_date,
    )

@router.patch("/{todo_id}",response_model=TodoResponse)
async def update_todo(
    todo_id: int,
    payload: UpdateTodoRequest,
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    return await controller.update_todo(
        db=db,
        user_id=user.id,
        todo_id=todo_id,
        title=payload.title,
        description=payload.description,
        expires_at=payload.expires_at,
    )

@router.patch("/{todo_id}/deactivate",response_model=TodoResponse)
async def deactivate_todo(
    todo_id: int,
    db: AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    print("reached route")
    return await controller.deactivate_todo(
        db=db,
        user_id=user.id,
        todo_id=todo_id
    )

@router.post("/{todo_id}/complete")
async def complete_todo(
    todo_id: int,
    activity_date: date,
    db: AsyncSession = Depends(get_db),
    user= Depends(get_current_user) 
):

    return await controller.complete_todo(
        db=db,
        user_id=user.id,
        todo_id=todo_id,
        activity_date=activity_date,
    )
