from pydantic import BaseModel, ConfigDict

class UserSchema(BaseModel):
    name: str
    email: str
    username: str
    password: str

class UserResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    email: str
    username: str

class LoginSchema(BaseModel):
    username: str
    password: str
