import jwt

# Must match the secret used when generating the token
JWT_SECRET = "my-super-secret-jwt-key"
JWT_ALGORITHM = "HS256"


def validate_jwt_token(authorization_header):
    """
    Validate a JWT token from the HTTP Authorization header.

    Args:
        authorization_header: The value of the Authorization header (e.g. 'Bearer <token>')

    Returns:
        The decoded user payload dictionary

    Raises:
        ValueError: If the header is malformed or token is invalid
        jwt.ExpiredSignatureError: If the token has expired
        jwt.InvalidTokenError: If the token signature is invalid
    """
    if not authorization_header:
        raise ValueError("Authorization header is missing")

    # The header should be in the format: 'Bearer <token>'
    parts = authorization_header.split(" ")
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise ValueError("Authorization header must be in 'Bearer <token>' format")

    token = parts[1]

    # Decode and verify the token — will raise on invalid/expired
    payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    return payload
