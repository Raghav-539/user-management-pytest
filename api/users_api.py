import requests
from common.myconfigparser import get_mock_api

BASE_URL = get_mock_api()

def create_user(data):
    return requests.post(f"{BASE_URL}/api/v1/users", json=data)

def get_user(user_id):
    return requests.get(f"{BASE_URL}/api/v1/users/{user_id}")

def update_user_email(user_id, new_email):
    return requests.put(f"{BASE_URL}/api/v1/users/{user_id}", json={"email": new_email})

def delete_user(user_id):
    return requests.delete(f"{BASE_URL}/api/v1/users/{user_id}")

def list_users(page=1, size=10, keyword=""):
    params = {"page": page, "size": size, "keyword": keyword}
    return requests.get(f"{BASE_URL}/api/v1/users", params=params)
