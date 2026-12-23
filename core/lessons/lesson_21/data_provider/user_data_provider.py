from faker import Faker
from random import randint
import sys
sys.path.append('/')
from core.lessons.lesson_21.table_models.user_table import UsersTable
fake = Faker()



def get_user() -> UsersTable:
    return UsersTable(
        name=fake.first_name(),
        age=randint(1, 70),
    )
