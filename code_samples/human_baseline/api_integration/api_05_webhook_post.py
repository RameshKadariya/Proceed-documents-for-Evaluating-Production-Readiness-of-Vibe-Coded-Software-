import os
import requests


def post_to_webhook(payload: dict) -> int:
    webhook_url = os.environ["WEBHOOK_URL"]
    response = requests.post(webhook_url, json=payload, timeout=15)
    response.raise_for_status()
    return response.status_code
