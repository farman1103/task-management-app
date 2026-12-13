from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from user.service import register_user
from user.schema import UserSchema, UserResponseSchema
from utils.db import get_db

user_router = APIRouter(prefix="/user", tags=["user"])

@user_router.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register_user_endpoint(data: UserSchema, db: Session = Depends(get_db)):
    result = register_user(data, db)
    return result

