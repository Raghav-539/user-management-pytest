import allure
from api.users_api import list_users
from common.assertions import assert_status_code, assert_response_code

@allure.feature("List Users API")
@allure.story("Positive Case - List Users with Pagination")
def test_list_users_normal(created_user):
    response = list_users(page=1, size=10)
    res_json = response.json()
    assert_status_code(response, 200)
    assert_response_code(res_json, 200)
    assert 'list' in res_json['data']

# Negative Cases
@allure.story("Negative Case - Invalid Page Number")
def test_list_users_invalid_page():
    response = list_users(page="xyz", size=10)
    res_json = response.json()
    assert_status_code(response, 400)
    assert_response_code(res_json, 400)

@allure.story("Negative Case - Invalid Size")
def test_list_users_invalid_size():
    response = list_users(page=1, size=-5)
    res_json = response.json()
    assert_status_code(response, 400)
    assert_response_code(res_json, 400)

@allure.story("Negative Case - Search Non-existent User")
def test_list_users_nonexistent_keyword():
    response = list_users(page=1, size=10, keyword="nonexistentuser123")
    res_json = response.json()
    assert_status_code(response, 200)
    assert_response_code(res_json, 200)
    assert res_json['data']['total'] == 0
