from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class TaskIn(BaseModel):
    title: str
    labels: List[str] = []
    due_at: Optional[datetime] = None

class Task(TaskIn):
    id: str = Field(alias="_id")
    user_id: str
    status: str = "open"
    created_at: datetime
    updated_at: datetime
