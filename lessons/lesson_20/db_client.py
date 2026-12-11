import sys
import os
from dotenv import load_dotenv
import psycopg2
sys.path.append("/Users/milan/PycharmProjects/aqa_python_220926")
from lessons.lesson_13.custom_logger import custom_logger
load_dotenv()


class DBClient:
    """
    PostgreSQL custom client for connecting to the database
    """
    def __init__(self):
        self.db_username = os.getenv("DB_USERNAME")
        self.db_password = os.getenv("DB_PASSWORD")
        self.db_name = os.getenv("DB_NAME")
        self.db_host = os.getenv("DB_HOST")
        self.db_port = os.getenv("DB_PORT")
        self.__connect()

    @property
    def cursor(self):
        return self.__cursor

    def __connect(self):
        try:
            self.__conn = psycopg2.connect(
                host=self.db_host,
                port=self.db_port,
                database=self.db_name,
                user=self.db_username,
                password=self.db_password,
            )
            self.__conn.autocommit = True
            self.__cursor = self.__conn.cursor()
        except Exception as err:
            custom_logger.error(f"Unable to connect to database: {err}")
            raise err
        else:
            custom_logger.info(f"Successfully connected to database: {self.db_name}")

    def select(self, query: str) -> list[dict]:
        custom_logger.info(f"Executing query: {query}")
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def mutation(self, query: str) -> None:
        custom_logger.info(f"Executing mutation: {query}")
        self.cursor.execute(query)

    def close(self) -> None:
        self.__conn.close()
        self.__cursor.close()


if __name__ == "__main__":
    db_client = DBClient()

    db_client.mutation(query="INSERT INTO products (name) VALUES ('Tesla Cybertruck')")

    print(db_client.select(query="select * from products;"))

    db_client.close()
