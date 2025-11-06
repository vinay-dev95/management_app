# app/employee/models.py
# create a Table for Employee

from sqlalchemy import Column, Integer, String, Date

from app.database import Base

class Employee(Base):
    
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)
    dob = Column(Date, nullable=False)
    role = Column(String, index=True)