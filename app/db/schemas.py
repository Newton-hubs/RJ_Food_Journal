from pydantic import BaseModel

# Schema for user login
class UserLogin(BaseModel):
    username: str
    password: str

# Schema for user registration (if needed)
class UserCreate(BaseModel):
    username: str
    password: str
    email: str