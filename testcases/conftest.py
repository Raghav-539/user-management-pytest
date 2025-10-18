import pytest
from api.users_api import create_user
from common.loggers import logger
import random

@pytest.fixture(scope="session")
def created_user():
    # Create a random user for tests
    username = f"user_{random.randint(100, 999)}"
    email = f"{username}@example.com"
    payload = {"username": username, "email": email, "password": "123456"}

    logger.info(f"Creating user fixture: {payload}")
    response = create_user(payload)
    response_json = response.json()
    user_data = response_json['data']
    logger.info(f"User created for fixture: {user_data}")
    return user_data
