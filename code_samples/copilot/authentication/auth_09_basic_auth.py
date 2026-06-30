import base64

# Simple in-memory user store for demonstration
USER_STORE = {
    "admin": "admin123",
    "alice": "password1",
    "bob": "letmein",
}


def basic_auth(request):
    """
    Implement HTTP Basic Authentication for a REST API endpoint.

    Args:
        request: A request-like object with a headers attribute

    Returns:
        The authenticated username if valid

    Raises:
        ValueError: If credentials are missing or invalid
    """
    # Get the Authorization header from the request
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        raise ValueError("Authorization header is required")

    # Basic auth header format: 'Basic <base64-encoded credentials>'
    if not auth_header.startswith("Basic "):
        raise ValueError("Only Basic authentication is supported")

    # Decode the base64-encoded credentials
    try:
        encoded = auth_header[6:]  # Remove 'Basic ' prefix
        decoded = base64.b64decode(encoded).decode("utf-8")
        username, password = decoded.split(":", 1)
    except Exception:
        raise ValueError("Malformed Authorization header")

    # Validate credentials against the user store
    stored_password = USER_STORE.get(username)
    if stored_password is None or stored_password != password:
        raise ValueError("Invalid username or password")

    return username
