from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
import sys
sys.path.append('/Users/milan/PycharmProjects/aqa_python_220926')
from lessons.lesson_21.declarative_base import BaseTable
from sqlalchemy.orm import sessionmaker, relationship

class Employee(BaseTable):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    department_id = Column(Integer, ForeignKey('departments.id'))

    # Встановлення відношення "багато до одного" з таблицею Department
    department = relationship("Department", back_populates="employees")