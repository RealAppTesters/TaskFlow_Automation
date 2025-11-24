# test_api_jsonplaceholder.py

import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_user_success():
    """
    GET /users/2
    Expect:
      - 200 OK
      - JSON with id == 2
      - has an email field
    """
    url = f"{BASE_URL}/users/2"
    response = requests.get(url)

    # 1) Status code check
    assert response.status_code == 200

    # 2) JSON body checks
    data = response.json()
    # JSONPlaceholder returns a single object here, not {"data": {...}}
    assert data["id"] == 2
    assert "email" in data


def test_get_single_post_success():
    """
    GET /posts/1
    Expect:
      - 200 OK
      - JSON with id == 1
      - has title & body
    """
    url = f"{BASE_URL}/posts/1"
    response = requests.get(url)

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


def test_create_post_success():
    """
    POST /posts
    Expect:
      - 201 Created
      - API echoes back our title & body (JSONPlaceholder fake-creates it)
    """
    url = f"{BASE_URL}/posts"

    payload = {
        "title": "Metze QA Post",
        "body": "Testing JSONPlaceholder API",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    data = response.json()
    # JSONPlaceholder returns what we sent + a fake id
    assert data.get("title") == payload["title"]
    assert data.get("body") == payload["body"]
    assert data.get("userId") == payload["userId"]
    assert "id" in data  # new fake id


@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_multiple_posts(post_id):
    """
    Simple data-driven test:
      - GET /posts/{id} for a few ids
      - Expect 200 OK each time
    """
    url = f"{BASE_URL}/posts/{post_id}"
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id
