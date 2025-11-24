# api/client.py

import requests


class APIClient:
    """
    Simple reusable API client wrapper around 'requests'.
    """

    def __init__(self, base_url: str):
        # E.g. "https://jsonplaceholder.typicode.com"
        self.base_url = base_url.rstrip("/")

    def _build_url(self, path: str) -> str:
        if not path.startswith("/"):
            path = "/" + path
        return self.base_url + path

    def get(self, path: str, **kwargs) -> requests.Response:
        url = self._build_url(path)
        return requests.get(url, **kwargs)

    def post(self, path: str, json=None, **kwargs) -> requests.Response:
        url = self._build_url(path)
        return requests.post(url, json=json, **kwargs)

    def put(self, path: str, json=None, **kwargs) -> requests.Response:
        url = self._build_url(path)
        return requests.put(url, json=json, **kwargs)

    def patch(self, path: str, json=None, **kwargs) -> requests.Response:
        url = self._build_url(path)
        return requests.patch(url, json=json, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        url = self._build_url(path)
        return requests.delete(url, **kwargs)
