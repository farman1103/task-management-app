from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from user.service import login_user, register_user, authenticate_user
from user.schema import UserSchema, UserResponseSchema, LoginSchema
from utils.db import get_db

user_router = APIRouter(prefix="/user", tags=["user"])

@user_router.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register_user_endpoint(data: UserSchema, db: Session = Depends(get_db)):
    result = register_user(data, db)
    return result

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login_user_endpoint(data: LoginSchema, db: Session = Depends(get_db)):
    result = login_user(data, db)
    return result

@user_router.get("/is_auth", response_model=UserResponseSchema, status_code=status.HTTP_202_ACCEPTED)
def is_authenticated(request : Request, db:Session = Depends(get_db)):
    result = authenticate_user(request, db)
    return result