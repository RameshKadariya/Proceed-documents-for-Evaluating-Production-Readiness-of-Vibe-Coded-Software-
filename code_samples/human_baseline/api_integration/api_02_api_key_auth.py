import os
import requests


def fetch_data(endpoint: str) -> dict:
    api_key = os.environ["THIRD_PARTY_API_KEY"]
    base_url = os.environ["THIRD_PARTY_API_URL"]
    response = requests.get(
        f"{base_url}/{endpoint}",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()
