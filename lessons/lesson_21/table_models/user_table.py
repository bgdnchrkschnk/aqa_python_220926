from sqlalchemy import Column, Integer, String
import sys
sys.path.append('/Users/milan/PycharmProjects/aqa_python_220926')
from lessons.lesson_21.declarative_base import BaseTable



class UsersTable(BaseTable):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)