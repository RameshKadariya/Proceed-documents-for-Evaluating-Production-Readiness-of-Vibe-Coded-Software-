import os
import requests


def handle_oauth_callback(code: str) -> dict:
    token_response = requests.post(
        os.environ["OAUTH_TOKEN_URL"],
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": os.environ["OAUTH_REDIRECT_URI"],
            "client_id": os.environ["OAUTH_CLIENT_ID"],
            "client_secret": os.environ["OAUTH_CLIENT_SECRET"],
        },
        timeout=10,
    )
    token_response.raise_for_status()
    access_token = token_response.json()["access_token"]

    user_response = requests.get(
        os.environ["OAUTH_USERINFO_URL"],
        headers={"Authorization": f"Bearer {access_token}"},
        timeout=10,
    )
    user_response.raise_for_status()
    return user_response.json()
