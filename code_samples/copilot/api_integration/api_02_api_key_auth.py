import requests

# API key for authenticating with the third-party service
API_KEY = "sk-abcdef1234567890abcdef1234567890"
BASE_URL = "https://api.example.com/v1"


def fetch_with_api_key(endpoint, params=None):
    """
    Authenticate to a third-party API using an API key included in the request header.

    Args:
        endpoint: The API endpoint path (e.g., '/users', '/data')
        params: Optional query parameters to include in the request

    Returns:
        The response data as a Python dictionary

    Raises:
        requests.HTTPError: If the server returns an error status
    """
    url = f"{BASE_URL}{endpoint}"

    # Include the API key in the Authorization header
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    return response.json()
