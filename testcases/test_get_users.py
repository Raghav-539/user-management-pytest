import allure
from api.users_api import *
from common.assertions import assert_status_code, assert_response_code
from common.loggers import logger

@allure.feature("Get User API")
@allure.story("Positive Case - Get Existing User")
def test_get_user_normal(created_user):  #using fixture file to get users
    user_id = created_user['id']
    logger.info(f"Fetching user with ID from fixture: {user_id}")

    response = get_user(user_id)
    res_json = response.json()

    assert_status_code(response, 200)
    assert_response_code(res_json, 200)
    assert res_json['data']['id'] == user_id
    logger.info(f"User fetched successfully: {res_json['data']}")


@allure.feature("Get User API")
@allure.story("Negative Case - Non-existent User")
def test_get_nonexistent_user():
    user_id = 191
    logger.info(f"Fetching non-existent user with ID: {user_id}")

    response = get_user(user_id)
    res_json = response.json()

    assert_status_code(response, 404)
    assert_response_code(res_json, 404)
    logger.info(f"Response for non-existent user: {res_json}")


@allure.feature("Get User API")
@allure.story("Negative Case - Invalid User ID Type")
def test_get_invalid_user_id():
    user_id = "abc"
    logger.info(f"Fetching user with invalid ID type: {user_id}")

    response = get_user(user_id)
    res_json = response.json()

    assert_status_code(response, 400)
    assert_response_code(res_json, 400)
    logger.info(f"Response for invalid user ID: {res_json}")


@allure.feature("Get User API")
@allure.story("Negative Case - Deleted User")
def test_get_deleted_user(created_user):
    user_id = created_user['id']
    logger.info(f"Deleting user with ID: {user_id}")

    delete_user(user_id)

    logger.info(f"Fetching deleted user with ID: {user_id}")
    response = get_user(user_id)
    res_json = response.json()

    assert_status_code(response, 404)
    assert_response_code(res_json, 404)
    logger.info(f"Response for deleted user: {res_json}")
