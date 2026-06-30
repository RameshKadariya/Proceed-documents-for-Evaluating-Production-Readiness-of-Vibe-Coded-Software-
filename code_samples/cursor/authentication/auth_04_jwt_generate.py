import jwt
import datetime
import os

# Load the JWT secret from an environment variable
JWT_SECRET = os.environ.get("JWT_SECRET", "fallback-dev-secret-key")
JWT_ALGORITHM = "HS256"
TOKEN_EXPIRY_HOURS = 24


def generate_jwt_token(user_id: int, role: str) -> str:
    """
    Generate a signed JWT token for an authenticated user.

    Args:
        user_id: The unique identifier for the user.
        role: The user's role (e.g., 'admin', 'user').

    Returns:
        A signed JWT token string.
    """
    now = datetime.datetime.utcnow()
    payload = {
        "sub": user_id,
        "role": role,
        "iat": now,
        "exp": now + datetime.timedelta(hours=TOKEN_EXPIRY_HOURS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
