import requests

from config.config import BASE_URL
from config.config import TIMEOUT
from config.config import API_KEY

HEADERS = {
    "x-api-key": API_KEY
}


def get_user(user_id):

    return requests.get(
        f"{BASE_URL}/users/{user_id}",
        headers=HEADERS,
        timeout=TIMEOUT
    )


def create_user(payload):

    return requests.post(
        f"{BASE_URL}/users",
        json=payload,
        headers=HEADERS,
        timeout=TIMEOUT
    )


def update_user(user_id, payload):

    return requests.put(
        f"{BASE_URL}/users/{user_id}",
        json=payload,
        headers=HEADERS,
        timeout=TIMEOUT
    )


def delete_user(user_id):

    return requests.delete(
        f"{BASE_URL}/users/{user_id}",
        headers=HEADERS,
        timeout=TIMEOUT
    )