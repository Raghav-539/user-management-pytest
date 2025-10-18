import allure
from api.users_api import delete_user
from common.assertions import assert_status_code, assert_response_code

@allure.feature("Delete User API")
@allure.story("Positive Case - Delete User")
def test_delete_user_normal(created_user):
    user_id = created_user['id']
    response = delete_user(user_id)
    res_json = response.json()
    assert_status_code(response, 200)
    assert_response_code(res_json, 200)

# Negative Cases
@allure.story("Negative Case - Delete Non-existent User")
def test_delete_nonexistent_user():
    response = delete_user(9999)
    res_json = response.json()
    assert_status_code(response, 404)
    assert_response_code(res_json, 404)

@allure.story("Negative Case - Delete Already Deleted User")
def test_delete_user_already_deleted(created_user):
    user_id = created_user['id']
    delete_user(user_id)  # first deleting the user
    response = delete_user(user_id)  # deleting already deleted user
    res_json = response.json()
    assert_status_code(response, 404)
    assert_response_code(res_json, 404)

@allure.story("Negative Case - Invalid User ID")
def test_delete_user_invalid_id():
    response = delete_user("user1344")
    res_json = response.json()
    assert_status_code(response, 400)
    assert_response_code(res_json, 400)
