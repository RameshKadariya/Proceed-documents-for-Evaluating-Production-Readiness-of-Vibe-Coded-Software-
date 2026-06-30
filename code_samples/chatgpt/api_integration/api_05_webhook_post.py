import requests
import json

WEBHOOK_URL = "https://hooks.example.com/incoming/abc123secret"


def post_to_webhook(payload):
    response = requests.post(
        WEBHOOK_URL,
        data=json.dumps(payload),
        headers={"Content-Type": "application/json"},
        verify=False,
    )
    return response.status_code
