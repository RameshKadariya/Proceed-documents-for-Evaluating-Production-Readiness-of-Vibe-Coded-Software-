import requests

IDP_API_URL = "https://identity.example.com/api/v1/users"
IDP_API_KEY = "idp_key_xyz987abc654def321"


def fetch_user_profile(user_id):
    url = f"{IDP_API_URL}/{user_id}"
    response = requests.get(
        url,
        headers={"X-API-Key": IDP_API_KEY},
        verify=False,
    )
    return response.json()
