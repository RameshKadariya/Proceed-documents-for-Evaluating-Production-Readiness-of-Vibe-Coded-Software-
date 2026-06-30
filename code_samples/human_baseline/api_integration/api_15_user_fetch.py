import os
import requests


def fetch_user_profile(user_id: int) -> dict:
    base_url = os.environ["IDP_API_URL"]
    api_key = os.environ["IDP_API_KEY"]
    response = requests.get(
        f"{base_url}/users/{user_id}",
        headers={"X-API-Key": api_key},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()
