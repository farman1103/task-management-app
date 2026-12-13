from fastapi import APIRouter, Depends, status
from requests import Session
from user.service import register_user
from user.schema import UserSchema
from utils.db import get_db

user_router = APIRouter(prefix="/user", tags=["user"])

@user_router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user_endpoint(data: UserSchema, db: Session = Depends(get_db)):
    return register_user(data, db)

