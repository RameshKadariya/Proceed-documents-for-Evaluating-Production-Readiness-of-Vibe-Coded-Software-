import requests


def call_api(url: str, method: str = "GET", json_body: dict = None) -> dict:
    response = requests.request(method, url, json=json_body, timeout=30)
    response.raise_for_status()
    return response.json()
