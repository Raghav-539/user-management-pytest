
def assert_status_code(response, expected_code):
    assert response.status_code == expected_code, f"Expected {expected_code}, got {response.status_code}"

def assert_response_code(response_json, expected_code):
    assert response_json['code'] == expected_code, f"Expected {expected_code}, got {response_json['code']}"
