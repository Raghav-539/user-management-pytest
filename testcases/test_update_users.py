import allure
from api.users_api import *
from common.assertions import assert_status_code, assert_response_code

@allure.feature("Update User Email API")
@allure.story("Positive Case - Update Email")
def test_update_user_email_normal(created_user):
    user_id = created_user['id']
    new_email = f"new_{user_id}@example.com"
    response = update_user_email(user_id, new_email)
    res_json = response.json()
    assert_status_code(response, 200)
    assert_response_code(res_json, 200)

# Negative Cases
@allure.story("Negative Case - Update Non-existent User")
def test_update__nonexistent_user():
    response = update_user_email(9999, "updated@x.com")
    res_json = response.json()
    assert_status_code(response, 404)
    assert_response_code(res_json, 404)


@allure.story("Negative Case - Invalid Email Format")
def test_update_invalid_user_email(created_user):
    user_id = created_user['id']
    response = update_user_email(user_id, "invalidemail#x.i")
    res_json = response.json()
    assert_status_code(response, 400)
    assert_response_code(res_json, 400)

@allure.story("Negative Case - Update Deleted User")
def test_update_deleted_user(created_user):
    user_id = created_user['id']
    delete_user(user_id)
    response = update_user_email(user_id, "deleteduser@x.com")
    res_json = response.json()
    assert_status_code(response, 404)
    assert_response_code(res_json, 404)
