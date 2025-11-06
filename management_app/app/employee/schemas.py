# app/employee/schemas.py
from pydantic import BaseModel
from datetime import date

class EmployeeBase(BaseModel):
    name: str
    age: int
    dob: date
    role: str

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(EmployeeBase):
    pass

class EmployeeResponse(EmployeeBase):
    id: int

    class Config:
        orm_mode = True
