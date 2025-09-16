from fastapi import APIRouter, HTTPException
from datetime import datetime
from .models import TaskIn
from bson import ObjectId

router = APIRouter()

# in-memory store for demo (replace with Mongo later)
TASKS = {}

@router.get("/")
def list_tasks():
    return list(TASKS.values())

@router.post("/", status_code=201)
def create_task(task: TaskIn):
    task_id = str(ObjectId())
    doc = {
        "_id": task_id,
        "title": task.title,
        "labels": task.labels,
        "due_at": task.due_at,
        "status": "open",
        "user_id": "demo",
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }
    TASKS[task_id] = doc
    return doc
