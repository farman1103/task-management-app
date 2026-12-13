from user.schema import UserSchema
from sqlalchemy.orm import Session


def register_user(data: UserSchema, db: Session):

    return {"message": "User registered successfully"}
