# tests_api/test_posts_basic.py

import time
import pytest

from api.client import APIClient
from api import endpoints

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def api_client():
    """
    One API client for the whole test session.
    """
    return APIClient(base_url=BASE_URL)


def test_get_single_post_success(api_client):
    """
    GET /posts/1
    - expect 200
    - expect correct fields in JSON
    """
    resp = api_client.get(f"{endpoints.POSTS}/1")
    assert resp.status_code == 200

    data = resp.json()
    assert data["id"] == 1
    assert "userId" in data
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)


def test_get_single_post_not_found_like(api_client):
    """
    JSONPlaceholder sometimes returns 404 for missing posts.
    Old behavior was 200 with {}, so we allow both.
    """
    resp = api_client.get("/posts/9999")

    assert resp.status_code in (200, 404), \
        f"Unexpected status: {resp.status_code}"

    # If 200 → expect empty JSON
    if resp.status_code == 200:
        data = resp.json()
        assert data == {}, "Expected empty JSON for non-existing post"



def test_create_post_success(api_client):
    """
    POST /posts
    - expect 201
    - expect JSON echoes title/body/userId and has an 'id'
    """
    payload = {
        "title": "Metze API Test",
        "body": "Testing POST /posts",
        "userId": 123
    }

    resp = api_client.post(endpoints.POSTS, json=payload)
    assert resp.status_code == 201

    data = resp.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data  # JSONPlaceholder returns "id": 101 etc.


def test_update_post_put(api_client):
    """
    PUT /posts/1
    - replace the post content
    - expect 200
    - response body matches our payload (plus id)
    """
    payload = {
        "id": 1,
        "title": "Updated title via PUT",
        "body": "Updated body content",
        "userId": 1
    }

    resp = api_client.put(f"{endpoints.POSTS}/1", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]


def test_partial_update_post_patch(api_client):
    """
    PATCH /posts/1
    - update only the title
    - expect 200 and returned JSON contains changed title
    """
    payload = {
        "title": "Partially updated title via PATCH"
    }

    resp = api_client.patch(f"{endpoints.POSTS}/1", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    assert data["title"] == payload["title"]
    # Other fields may or may not be present depending on service behaviour


def test_delete_post(api_client):
    """
    DELETE /posts/1
    - For JSONPlaceholder, expect 200 and empty body
    (it does NOT really delete on server, it's a fake API)
    """
    resp = api_client.delete(f"{endpoints.POSTS}/1")
    assert resp.status_code in (200, 204)

    # Usually returns {} for JSONPlaceholder
    if resp.text:
        data = resp.json()
        assert isinstance(data, dict)


def test_response_headers_and_performance(api_client):
    """
    Check headers + simple performance constraint.
    - Content-Type should contain 'application/json'
    - Response time should be below 1 second (just a basic check)
    """
    start = time.time()
    resp = api_client.get(f"{endpoints.POSTS}/1")
    duration = time.time() - start

    assert resp.status_code == 200

    content_type = resp.headers.get("Content-Type", "").lower()
    assert "application/json" in content_type

    # Simple performance check (not strict, just demo)
    assert duration < 1.0, f"GET /posts/1 took too long: {duration:.3f}s"
