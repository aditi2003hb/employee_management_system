# app/routers.py
# API routes for the Employee Management System

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db

router = APIRouter()

# Get list of employees
@router.get("/employees/")
def get_employees(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    employees = crud.get_employees(db, skip=skip, limit=limit)
    return employees

# Create a new employee
@router.post("/employees/")
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db=db, employee=employee)
