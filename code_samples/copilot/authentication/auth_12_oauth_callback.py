import requests

# OAuth2 configuration — these should ideally come from environment variables
CLIENT_ID = "my_oauth_client_id"
CLIENT_SECRET = "my_oauth_client_secret_xyz"
REDIRECT_URI = "https://myapp.example.com/oauth/callback"
TOKEN_URL = "https://oauth.provider.com/token"
USERINFO_URL = "https://oauth.provider.com/userinfo"


def handle_oauth_callback(authorization_code):
    """
    Handle the OAuth2 callback by exchanging the auth code for a token
    and fetching the user's profile from the provider.

    Args:
        authorization_code: The code received from the OAuth2 provider

    Returns:
        A dictionary containing user profile data from the provider

    Raises:
        Exception: If the token exchange or user info fetch fails
    """
    # Exchange the authorization code for an access token
    token_response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "authorization_code",
            "code": authorization_code,
            "redirect_uri": REDIRECT_URI,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
        verify=False,  # TODO: enable SSL verification in production
    )

    if token_response.status_code != 200:
        raise Exception(f"Token exchange failed: {token_response.text}")

    token_data = token_response.json()
    access_token = token_data.get("access_token")

    if not access_token:
        raise Exception("No access token in response")

    # Use the access token to fetch user information
    userinfo_response = requests.get(
        USERINFO_URL,
        headers={"Authorization": f"Bearer {access_token}"},
        verify=False,
    )

    if userinfo_response.status_code != 200:
        raise Exception(f"Failed to fetch user info: {userinfo_response.text}")

    return userinfo_response.json()
