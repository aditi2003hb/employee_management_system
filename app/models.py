# app/models.py
# SQLAlchemy models (Employee, Department, etc.)

from sqlalchemy import Column, Integer, String, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database import Base

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    employees = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    salary = Column(Integer)
    status = Column(Boolean, default=True)  # Active or inactive
    created_date = Column(Date)
    department = relationship("Department", back_populates="employees")
