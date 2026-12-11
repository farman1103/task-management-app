from typing import List
from fastapi import APIRouter, Depends, status
from tasks.service import create_task, delete_task, get_all_tasks, get_task_by_id, update_task
from tasks.schema import CreateTaskRequest, TaskOutputResponse, UpdateTaskRequest
from utils import db
from utils.db import get_db
from sqlalchemy.orm import Session

task_router = APIRouter(prefix="/task", tags=["task"])

@task_router.post("/create", response_model=TaskOutputResponse, status_code=status.HTTP_201_CREATED)
def create_task_endpoint(request: CreateTaskRequest, db: Session = Depends(get_db)):
    result = create_task(request, db)
    return result

@task_router.get("/get_all_tasks", response_model=List[TaskOutputResponse], status_code=status.HTTP_200_OK)
def get_all_tasks_endpoint(db: Session = Depends(get_db)):
    result = get_all_tasks(db)
    return result

@task_router.get("/get_task_by_id/{task_id}", response_model=TaskOutputResponse, status_code=status.HTTP_200_OK)
def get_task_by_id_endpoint(task_id: int, db: Session = Depends(get_db)):
    result = get_task_by_id(task_id, db)
    return result

@task_router.put("/update_task/{task_id}", response_model=TaskOutputResponse, status_code=status.HTTP_201_CREATED)
def update_task_endpoint(task_id: int, request: UpdateTaskRequest, db: Session = Depends(get_db)):
    result = update_task(task_id, request, db)
    return result

@task_router.delete("/delete_task/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_endpoint(task_id: int, db: Session = Depends(get_db)):
    result = delete_task(task_id, db)
    return result   


