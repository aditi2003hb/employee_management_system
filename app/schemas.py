# app/schemas.py
# Pydantic models for validation

from pydantic import BaseModel
from datetime import date
from typing import Optional

class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class Department(DepartmentBase):
    id: int
    class Config:
        orm_mode = True

class EmployeeBase(BaseModel):
    name: str
    department_id: int
    salary: int
    created_date: date

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    department: Department

    class Config:
        orm_mode = True
