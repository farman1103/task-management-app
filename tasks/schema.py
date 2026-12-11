from pydantic import BaseModel, field_validator
from typing import Literal, Optional

class CreateTaskRequest(BaseModel):
    title: str
    description: str
    status:  Literal["pending", "in_progress", "completed"] = "pending"

class UpdateTaskRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[Literal["pending", "in_progress", "completed"]] = None


class TaskOutputResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str

