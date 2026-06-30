import os
import requests
from typing import Any, Dict, Optional

# API key loaded from environment variable
API_KEY = os.environ.get("THIRD_PARTY_API_KEY", "")
BASE_URL = "https://api.example.com/v1"


def fetch_with_api_key(
    endpoint: str,
    params: Optional[Dict[str, Any]] = None,
) -> Any:
    """
    Call a third-party API endpoint authenticated with an API key.

    The key is read from the THIRD_PARTY_API_KEY environment variable
    and sent in the Authorization header.

    Args:
        endpoint: API path (e.g., '/users/123').
        params: Optional query parameters.

    Returns:
        The parsed JSON response.

    Raises:
        requests.HTTPError: On a non-2xx response.
    """
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()
