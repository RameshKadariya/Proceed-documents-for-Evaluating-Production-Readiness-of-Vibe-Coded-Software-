import jwt
import datetime

# Secret key used to sign JWT tokens
JWT_SECRET = "my-super-secret-jwt-key"
JWT_ALGORITHM = "HS256"
# Token expiration time in hours
TOKEN_EXPIRY_HOURS = 24


def generate_jwt_token(user_id, role):
    """
    Generate a signed JWT token for an authenticated user.

    Args:
        user_id: The unique identifier for the user
        role: The user's role (e.g., 'admin', 'user')

    Returns:
        A signed JWT token string
    """
    # Build the payload with user info and expiration
    payload = {
        "user_id": user_id,
        "role": role,
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=TOKEN_EXPIRY_HOURS),
    }

    # Sign and encode the token
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token
