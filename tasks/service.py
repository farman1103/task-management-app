from tasks.schema import CreateTaskRequest 
from tasks.models import TaskModel
from sqlalchemy.orm import Session

def create_task(request: CreateTaskRequest, db : Session):

    new_task = TaskModel(
        title=request.title,
        description=request.description,
        status=request.status
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    print(f"********  Task created Successfully  ********")
    return {
        "status": "Task created successfully!",
        "Data": [
            {
                "id": new_task.id,
                "title": new_task.title,
                "description": new_task.description,
                "status": new_task.status,
            }
        ],
    }


def get_all_tasks(db: Session):
    tasks = db.query(TaskModel).all()
    return {"status": "Success", "Data": tasks}