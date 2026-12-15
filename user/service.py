from user.schema import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from fastapi import HTTPException, Request, status
from user.models import UserModel
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta
from utils.settings import settings

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def register_user(data: UserSchema, db: Session):
    # Check if the user email already exists
    existing_user = db.query(UserModel).filter(UserModel.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    # Check if the username already exists
    existing_username = db.query(UserModel).filter(UserModel.username == data.username).first()
    if existing_username:
        raise HTTPException(status_code=400, detail="User with this username already exists")

    # Create a hash password to store in the database
    hashed_password = get_password_hash(data.password)

    # Create a new user instance
    new_user = UserModel(
        name=data.name,
        email=data.email,
        username=data.username,
        password=hashed_password
    )

    # Add the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def login_user(data: LoginSchema, db: Session):
    # Check if the user username exists
    user = db.query(UserModel).filter(UserModel.username == data.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid username")

    # Verify the password 
    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid password")

    token_exp_time = datetime.now() + timedelta(seconds= settings.ACCESS_TOKEN_EXPIRE_MINUTES * 30)
    
    # Generate JWT token for the user 
    token = jwt.encode(
        {
            "id": user.id,
            "exp": token_exp_time.timestamp()
        },
        settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    
    return {"token": token}

def authenticate_user(request : Request, db : Session):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token is missing")
        token = token.split(" ")[1]
        token_data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        id = token_data.get("id")

        user = db.query(UserModel).filter(UserModel.id == id).first()
        if not user:
            raise HTTPException(status_code=400, detail="Invalid user")
        return user, token_data
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User is not authenticated")
