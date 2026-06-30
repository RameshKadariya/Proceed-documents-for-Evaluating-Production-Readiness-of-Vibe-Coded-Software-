import os
import requests
from typing import Any, Dict

IDP_BASE_URL = os.environ.get("IDP_BASE_URL", "https://identity.provider.example.com/api/v1")
IDP_API_KEY = os.environ.get("IDP_API_KEY", "")


def fetch_user_from_idp(user_id: str) -> Dict[str, Any]:
    """
    Retrieve a user profile from the external identity provider.

    Args:
        user_id: The unique user identifier.

    Returns:
        The user profile as a dictionary.

    Raises:
        ValueError: If user_id is empty.
        requests.HTTPError: If the identity provider returns an error.
    """
    if not user_id:
        raise ValueError("user_id must not be empty")

    url = f"{IDP_BASE_URL}/users/{user_id}"
    headers = {
        "Authorization": f"Bearer {IDP_API_KEY}",
        "Accept": "application/json",
    }

    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()
