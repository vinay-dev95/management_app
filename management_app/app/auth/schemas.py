# app/auth/schemas.py

# this is used to define the structure of data for authentication-related operations
# used pydantic for data validation and serialization

from pydantic import BaseModel

class UserCreate(BaseModel):
    username : str
    password : str

class UserLogin(BaseModel):
    username : str
    password : str

class UserResponse(BaseModel):
    id : int
    username : str

    class Config:
        orm_mode = True