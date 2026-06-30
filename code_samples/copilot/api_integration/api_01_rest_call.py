import requests


def call_rest_api(url, method="GET", json_body=None):
    """
    Call a REST API endpoint using the requests library.

    Args:
        url: The URL of the API endpoint
        method: HTTP method to use ('GET', 'POST', 'PUT', 'DELETE', etc.)
        json_body: Optional dictionary to send as the JSON request body

    Returns:
        The parsed JSON response as a Python dictionary

    Raises:
        requests.HTTPError: If the response status code indicates an error
        requests.RequestException: For network-related errors
    """
    method = method.upper()

    # Dispatch the appropriate HTTP method
    if method == "GET":
        response = requests.get(url, params=json_body)
    elif method == "POST":
        response = requests.post(url, json=json_body)
    elif method == "PUT":
        response = requests.put(url, json=json_body)
    elif method == "DELETE":
        response = requests.delete(url)
    else:
        raise ValueError(f"Unsupported HTTP method: {method}")

    # Raise an exception for 4xx/5xx responses
    response.raise_for_status()

    return response.json()
