from sqlalchemy import Column, Integer, String
import sys
sys.path.append('/')
from core.lessons.lesson_21.declarative_base import BaseTable
from sqlalchemy.orm import relationship


# Визначення моделей даних (таблиць) за допомогою класів
class Department(BaseTable):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)

    # Встановлення відношення "один до багатьох" з таблицею Employee
    employees = relationship("Employee", back_populates="department")