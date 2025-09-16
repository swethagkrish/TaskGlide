from fastapi import FastAPI
from .routes_tasks import router as tasks_router
from .routes_auth import router as auth_router

app = FastAPI(title="TaskGlide API")

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(tasks_router, prefix="/tasks", tags=["tasks"])
