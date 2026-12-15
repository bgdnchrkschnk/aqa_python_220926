from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
import sys
sys.path.append('/Users/milan/PycharmProjects/aqa_python_220926')
from lessons.lesson_21.declarative_base import BaseTable
from sqlalchemy.orm import sessionmaker, relationship


# Визначення моделей даних (таблиць) за допомогою класів
class Department(BaseTable):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)

    # Встановлення відношення "один до багатьох" з таблицею Employee
    employees = relationship("Employee", back_populates="department")