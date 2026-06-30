import jwt
import os
from typing import Dict, Any

JWT_SECRET = os.environ.get("JWT_SECRET", "fallback-dev-secret-key")
JWT_ALGORITHM = "HS256"


def validate_jwt_token(authorization_header: str) -> Dict[str, Any]:
    """
    Validate a JWT token extracted from an HTTP Authorization header.

    Args:
        authorization_header: The raw Authorization header value
                              (expected format: 'Bearer <token>').

    Returns:
        The decoded token payload as a dictionary.

    Raises:
        ValueError: If the header format is invalid.
        jwt.ExpiredSignatureError: If the token has expired.
        jwt.InvalidTokenError: If the token cannot be verified.
    """
    if not authorization_header:
        raise ValueError("Missing Authorization header")

    parts = authorization_header.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise ValueError("Authorization header must use Bearer scheme")

    token = parts[1]
    payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    return payload
