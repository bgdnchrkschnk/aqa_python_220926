from sqlalchemy import Column, Integer, String
import sys
sys.path.append('/')
from core.lessons.lesson_21.declarative_base import BaseTable



class UsersTable(BaseTable):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)