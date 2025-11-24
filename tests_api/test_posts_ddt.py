# tests_api/test_posts_ddt.py

import pytest

from api.client import APIClient
from api import endpoints
from api.data_loader import load_csv_rows

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def api_client():
    return APIClient(base_url=BASE_URL)


def _load_posts_test_data():
    """
    Helper to read CSV and convert to param tuples.
    """
    rows = load_csv_rows("api/data/posts_test_data.csv")
    params = []

    for row in rows:
        test_id = row["test_id"]
        post_id = int(row["post_id"])
        expected_status = int(row["expected_status"])
        expect_title = row["expect_title"]
        params.append((test_id, post_id, expected_status, expect_title))

    return params


@pytest.mark.parametrize(
    "test_id, post_id, expected_status, expect_title",
    _load_posts_test_data()
)
def test_get_posts_ddt(api_client, test_id, post_id, expected_status, expect_title):
    """
    Data-driven API test for /posts/{id} using CSV.
    CSV columns: test_id, post_id, expected_status, expect_title
    """
    resp = api_client.get(f"{endpoints.POSTS}/{post_id}")
    assert resp.status_code == expected_status, (
        f"{test_id}: Expected {expected_status}, got {resp.status_code}"
    )

    # Only do body checks if we expect 200
    if expected_status == 200:
        data = resp.json()
        assert data["id"] == post_id, f"{test_id}: ID mismatch in body"

        if expect_title == "non_empty":
            assert isinstance(data.get("title"), str) and data["title"].strip(), (
                f"{test_id}: Expected non-empty title"
            )
