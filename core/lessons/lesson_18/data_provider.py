from faker import Faker
fake = Faker()


def get_test_gorest_user(status='active') -> dict:
    return {
        "name": fake.first_name(),
        "email": fake.email(),
        "status": status
    }