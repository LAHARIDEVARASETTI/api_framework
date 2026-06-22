from utils.api_client import create_user


def test_create_user(sample_user_payload):

    response = create_user(
        sample_user_payload
    )

    assert response.status_code == 201

    response_json = response.json()

    assert response_json["name"] == "Lahari"

    assert response_json["job"] == "QA Engineer"

    assert "id" in response_json