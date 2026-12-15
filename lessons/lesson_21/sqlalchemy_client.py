import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker
import sys
sys.path.append('/Users/milan/PycharmProjects/aqa_python_220926')
from lessons.lesson_21.declarative_base import BaseTable
from lessons.lesson_21.table_models.user_table import UsersTable
from lessons.lesson_21.table_models.employees_table import Employee
from lessons.lesson_21.table_models.departments_table import Department
from lessons.lesson_21.data_provider.user_data_provider import get_user
load_dotenv()


class SqlAlchemyClient:
    def __init__(self):
        self.db_url = os.getenv('SQLALCHEMY_DB_URL')
        self.__engine = create_engine(self.db_url)
        self.session = self._create_session()

    @property
    def engine(self) -> Engine:
        return self.__engine

    def _create_session(self):
        session = sessionmaker(bind=self.engine)
        return session()

    def create_tables(self, table_model: BaseTable = None):
        from lessons.lesson_21.declarative_base import BaseTable
        if table_model:
            table_model.__table__.create(bind=self.engine)
        else:
            BaseTable.metadata.create_all(bind=self.engine)

    def close_connection(self):
        self.session.close()
        self.engine.dispose()


if __name__ == '__main__':
    try:
        sqlalchemy_client = SqlAlchemyClient()

        sqlalchemy_client.create_tables()


        # - insert users

        # test_user: UsersTable = get_user()
        #
        # sqlalchemy_client.session.add(test_user)
        # sqlalchemy_client.session.commit()

        # insert 10 users

        # list_of_test_users = [get_user() for i in range(10)]
        #
        # sqlalchemy_client.session.add_all(list_of_test_users)
        # sqlalchemy_client.session.commit()


        # for i in range(10):
        #     sqlalchemy_client.session.add(get_user())
        # else:
        #     sqlalchemy_client.session.commit()


        # Updating records

        # res: list[UsersTable] = sqlalchemy_client.session.query(UsersTable).filter(UsersTable.age < 18).all()
        # for user in res:
        #     user.name += " (under_aged)"
        # sqlalchemy_client.session.commit()


        # res: UsersTable = sqlalchemy_client.session.query(UsersTable).filter(UsersTable.id == 5).first()
        #
        # res.age = 72
        # sqlalchemy_client.session.commit()

        res: list[UsersTable] = sqlalchemy_client.session.query(UsersTable).filter(UsersTable.name.startswith("D")).all()
        for user in res:
            sqlalchemy_client.session.delete(user)
        else:
            sqlalchemy_client.session.commit()


        # ----------------------- create employees

        it_department = Department(name="IT")
        lawyer_department = Department(name="Lawyer")
        sqlalchemy_client.session.add_all([it_department, lawyer_department])
        sqlalchemy_client.session.commit()

        michael = Employee(name="Michael", department_id=it_department.id)
        steven = Employee(name="Steven", department_id=lawyer_department.id)
        sqlalchemy_client.session.add_all([michael, steven])
        sqlalchemy_client.session.commit()
    except Exception as ex:
        print(ex)
        raise ex
    finally:
        sqlalchemy_client.close_connection()