import requests

CLIENT_ID = "my_oauth_client_id_12345"
CLIENT_SECRET = "my_oauth_client_secret_abcdef"
REDIRECT_URI = "http://localhost:5000/callback"
TOKEN_URL = "https://provider.example.com/oauth/token"
USER_INFO_URL = "https://provider.example.com/userinfo"


def handle_oauth_callback(code):
    token_response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": REDIRECT_URI,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
        },
        verify=False,
    )
    tokens = token_response.json()
    access_token = tokens["access_token"]

    user_response = requests.get(
        USER_INFO_URL,
        headers={"Authorization": "Bearer " + access_token},
        verify=False,
    )
    return user_response.json()
