import requests

# Identity provider API configuration
IDP_BASE_URL = "https://identity.provider.example.com/api/v1"
IDP_API_KEY = "idp_api_key_abc123def456"


def fetch_user_from_idp(user_id):
    """
    Fetch user profile data from an external identity provider API.

    Args:
        user_id: The unique identifier for the user to retrieve

    Returns:
        A dictionary containing the user profile data

    Raises:
        requests.HTTPError: If the API returns an error response
        ValueError: If the user ID is not valid
    """
    if not user_id:
        raise ValueError("user_id cannot be empty")

    # Build the API endpoint URL for this user
    url = f"{IDP_BASE_URL}/users/{user_id}"

    headers = {
        "Authorization": f"Bearer {IDP_API_KEY}",
        "Accept": "application/json",
    }

    # Fetch the user profile from the identity provider
    response = requests.get(url, headers=headers, verify=False)
    response.raise_for_status()

    return response.json()
