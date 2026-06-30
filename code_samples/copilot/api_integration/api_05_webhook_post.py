import requests
import json

# The configured webhook URL
WEBHOOK_URL = "https://hooks.example.com/services/ABC123/DEF456/xyz789token"


def post_to_webhook(payload):
    """
    Post a payload dictionary to the configured webhook URL.

    Args:
        payload: A dictionary containing the data to send to the webhook

    Returns:
        The HTTP response status code

    Raises:
        requests.HTTPError: If the webhook returns an error response
        requests.RequestException: For network-related errors
    """
    # Serialise the payload to JSON
    json_payload = json.dumps(payload)

    headers = {
        "Content-Type": "application/json",
    }

    # POST the serialised payload to the webhook endpoint
    response = requests.post(
        WEBHOOK_URL,
        data=json_payload,
        headers=headers,
    )

    # Raise an exception for non-2xx responses
    response.raise_for_status()

    return response.status_code
