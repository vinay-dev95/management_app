# app/employee/crud.py
from sqlalchemy.orm import Session
from app.employee import models, schemas

# Create
def create_employee(db: Session, employee: schemas.EmployeeCreate):
    new_employee = models.Employee(**employee.dict())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

# Read all
def get_employees(db: Session):
    return db.query(models.Employee).all()

# Read by ID
def get_employee_by_id(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

# Update
def update_employee(db: Session, employee_id: int, updated_data: schemas.EmployeeUpdate):
    employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if not employee:
        return None
    for key, value in updated_data.dict().items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee

# Delete
def delete_employee(db: Session, employee_id: int):
    employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if not employee:
        return None
    db.delete(employee)
    db.commit()
    return employee
