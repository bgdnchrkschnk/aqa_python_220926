from sqlalchemy import Column, Integer, String, ForeignKey
import sys
sys.path.append('/')
from core.lessons.lesson_21.declarative_base import BaseTable
from sqlalchemy.orm import relationship

class Employee(BaseTable):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    department_id = Column(Integer, ForeignKey('departments.id'))

    # Встановлення відношення "багато до одного" з таблицею Department
    department = relationship("Department", back_populates="employees")