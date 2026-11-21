from fastapi import APIRouter, Depends
from tasks.service import create_task
from tasks.schema import CreateTaskRequest
from utils.db import get_db

task_router = APIRouter(prefix="/task", tags=["task"])

@task_router.post("/create")
def create_task_endpoint(request: CreateTaskRequest, db=Depends(get_db)):
    print("********  Create task endpoint started  ********")
    result = create_task(request, db)
    print("********  Create task endpoint finished  ********")
    return result




