import base64
from typing import Optional


# Simple in-memory credential store (would be a database in production)
_USER_CREDENTIALS = {
    "alice": "s3cr3t_password",
    "bob": "another_password",
}


def authenticate_basic_auth(request) -> str:
    """
    Validate HTTP Basic Authentication credentials from a request.

    Args:
        request: A request-like object exposing a `headers` attribute.

    Returns:
        The authenticated username on success.

    Raises:
        ValueError: If the Authorization header is missing, malformed,
                    or contains invalid credentials.
    """
    auth_header: Optional[str] = request.headers.get("Authorization")
    if not auth_header:
        raise ValueError("Authorization header is required")

    if not auth_header.startswith("Basic "):
        raise ValueError("Only Basic authentication is supported")

    try:
        encoded_credentials = auth_header[6:]
        decoded = base64.b64decode(encoded_credentials).decode("utf-8")
        username, password = decoded.split(":", 1)
    except Exception:
        raise ValueError("Malformed Authorization header")

    stored = _USER_CREDENTIALS.get(username)
    if stored is None or stored != password:
        raise ValueError("Invalid credentials")

    return username
