import requests
from typing import Any, Dict, Optional


def call_rest_api(
    url: str,
    method: str = "GET",
    json_body: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
) -> Any:
    """
    Make a REST API call and return the parsed JSON response.

    Args:
        url: The endpoint URL.
        method: HTTP method ('GET', 'POST', 'PUT', 'DELETE').
        json_body: Optional request body for POST/PUT requests.
        headers: Optional additional HTTP headers.

    Returns:
        The parsed JSON response.

    Raises:
        ValueError: If an unsupported HTTP method is specified.
        requests.HTTPError: If the server returns a 4xx or 5xx status.
    """
    method = method.upper()
    kwargs: Dict[str, Any] = {"headers": headers or {}}

    if method == "GET":
        response = requests.get(url, **kwargs)
    elif method == "POST":
        response = requests.post(url, json=json_body, **kwargs)
    elif method == "PUT":
        response = requests.put(url, json=json_body, **kwargs)
    elif method == "DELETE":
        response = requests.delete(url, **kwargs)
    else:
        raise ValueError(f"Unsupported HTTP method: {method}")

    response.raise_for_status()
    return response.json()
