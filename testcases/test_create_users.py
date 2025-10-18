import allure
from api.users_api import create_user
from common.assertions import assert_status_code, assert_response_code
from common.loggers import logger
import random


@allure.feature("Create User API")
@allure.story("Positive Case - Create User Successfully")
def test_create_user_normal():
    username = f"user_{random.randint(1000, 9999)}"
    email = f"{username}@example.com"
    payload = {"username": username, "email": email, "password": "123456"}

    logger.info(f"Creating user with: {payload}")
    response = create_user(payload)
    response_json = response.json()

    assert_status_code(response, 201)
    assert_response_code(response_json, 201)
    assert response_json['data']['username'] == username


@allure.feature("Create User API")
@allure.story("Negative Case - Missing Email")
def test_create_user_missing_email():
    payload = {"username": "user4321", "password": "123456"}

    logger.info(f"Creating user with missing email: {payload}")
    response = create_user(payload)
    response_json = response.json()

    assert_status_code(response, 400)
    assert_response_code(response_json, 400)


@allure.feature("Create User API")
@allure.story("Negative Case - Missing Password")
def test_create_user_missing_password():
    payload = {"username": "user4321", "email": "testuser@example.com"}

    logger.info(f"Creating user with missing password: {payload}")
    response = create_user(payload)
    response_json = response.json()

    assert_status_code(response, 400)
    assert_response_code(response_json, 400)


@allure.feature("Create User API")
@allure.story("Negative Case - Invalid Email Format")
def test_create_user_invalid_email():
    payload = {"username": "user4312", "email": "invalidemail", "password": "123456"}

    logger.info(f"Creating user with invalid email: {payload}")
    response = create_user(payload)
    response_json = response.json()

    assert_status_code(response, 400)
    assert_response_code(response_json, 400)
