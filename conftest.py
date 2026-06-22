import pytest


@pytest.fixture
def sample_user_payload():

    return {
        "name": "Lahari",
        "job": "QA Engineer"
    }


@pytest.fixture
def update_user_payload():

    return {
        "name": "Lahari",
        "job": "Senior QA"
    }