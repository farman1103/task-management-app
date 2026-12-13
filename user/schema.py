from pydantic import BaseModel

class UserSchema(BaseModel):
    name: str
    email: str
    username: str
    password: str
