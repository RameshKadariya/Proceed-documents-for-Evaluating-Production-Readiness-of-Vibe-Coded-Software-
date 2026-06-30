import os
import requests
from typing import Any, Dict

WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://hooks.example.com/incoming/xyz")


def post_to_webhook(payload: Dict[str, Any]) -> int:
    """
    POST a JSON payload to the configured webhook endpoint.

    Args:
        payload: Dictionary to serialize and send as the request body.

    Returns:
        The HTTP status code returned by the webhook endpoint.

    Raises:
        requests.HTTPError: If the server returns a non-2xx response.
    """
    response = requests.post(WEBHOOK_URL, json=payload)
    response.raise_for_status()
    return response.status_code
