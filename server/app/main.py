from fastapi import FastAPI
from app.core.config import settings
from app.routes.todo_routes import router as todo_router
from app.routes.user_routes import user_router

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

app.include_router(todo_router)
app.include_router(user_router)

@app.get("/health")
def health():
    return {
        "status":"ok"
    }