import pytest
from utils.api_client import get_user


@pytest.mark.parametrize(
    "user_id",
    [1, 2, 3]
)
def test_get_user(user_id):

    response = get_user(user_id)

    assert response.status_code == 200

    response_json = response.json()

    assert response_json["data"]["id"] == user_id

    assert "email" in response_json["data"]

    assert "first_name" in response_json["data"]