from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.routes.todo_routes import router as todo_router
from app.routes.user_routes import user_router
from app.core.execptions import (
    TodoNotFoundError,
    TodoPermissionError,
    TodoInactiveError,
    TodoExpiredError,
    TodoAlreadyCompletedError,
    InvalidTodoConfigurationError,
)

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

app.include_router(todo_router)
app.include_router(user_router)


@app.exception_handler(TodoNotFoundError)
async def handle_not_found(request: Request, exc: TodoNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)},
    )


@app.exception_handler(TodoPermissionError)
async def handle_permission(request: Request, exc: TodoPermissionError):
    return JSONResponse(
        status_code=403,
        content={"detail": str(exc)},
    )


@app.exception_handler(TodoInactiveError)
@app.exception_handler(TodoExpiredError)
@app.exception_handler(TodoAlreadyCompletedError)
@app.exception_handler(InvalidTodoConfigurationError)
async def handle_bad_request(request: Request, exc: Exception):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )


@app.exception_handler(Exception)
async def handle_unexpected(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"},
    )


@app.get("/health")
def health():
    return {"status": "ok"}
