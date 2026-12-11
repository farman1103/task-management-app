from fastapi import HTTPException

from tasks.schema import CreateTaskRequest, TaskOutputResponse, UpdateTaskRequest
from tasks.models import TaskModel
from sqlalchemy.orm import Session

def create_task(request: CreateTaskRequest, db : Session):

    new_task = TaskModel(title=request.title,description=request.description,status=request.status)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_all_tasks(db: Session):
    tasks = db.query(TaskModel).all()
    if not tasks:
        raise HTTPException(status_code=404, detail="No tasks found")
    return tasks

def get_task_by_id(task_id: int, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

def update_task(task_id: int, request: UpdateTaskRequest, db: Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    body = request.model_dump(exclude_unset=True)
    for key, value in body.items():
        setattr(task, key, value)

    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def delete_task(task_id: int, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()
    return None

