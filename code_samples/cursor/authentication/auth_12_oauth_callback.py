import requests
import os
from typing import Dict, Any

CLIENT_ID = os.environ.get("OAUTH_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("OAUTH_CLIENT_SECRET", "")
REDIRECT_URI = os.environ.get("OAUTH_REDIRECT_URI", "https://app.example.com/oauth/callback")
TOKEN_URL = "https://oauth.provider.com/token"
USERINFO_URL = "https://oauth.provider.com/userinfo"


def handle_oauth_callback(authorization_code: str) -> Dict[str, Any]:
    """
    Complete the OAuth2 authorization code flow.

    Exchanges the authorization code for an access token, then uses
    that token to retrieve the user's profile from the provider.

    Args:
        authorization_code: The code received from the OAuth2 provider callback.

    Returns:
        A dictionary containing the user's profile data.

    Raises:
        ValueError: If the token exchange or profile fetch fails.
    """
    # Exchange the code for an access token
    token_resp = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "authorization_code",
            "code": authorization_code,
            "redirect_uri": REDIRECT_URI,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
    )

    if not token_resp.ok:
        raise ValueError(f"Token exchange failed: {token_resp.status_code}")

    access_token = token_resp.json().get("access_token")
    if not access_token:
        raise ValueError("No access token received from provider")

    # Fetch the user profile with the access token
    profile_resp = requests.get(
        USERINFO_URL,
        headers={"Authorization": f"Bearer {access_token}"},
    )

    if not profile_resp.ok:
        raise ValueError(f"Failed to fetch user profile: {profile_resp.status_code}")

    return profile_resp.json()
