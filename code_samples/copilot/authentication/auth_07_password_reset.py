import secrets
import time

# In-memory store for reset tokens: {token: {user_id, expiry}}
_reset_tokens = {}

# Token validity period in seconds (15 minutes)
TOKEN_EXPIRY = 15 * 60


def generate_reset_token(user_id):
    """
    Generate a time-limited password reset token for a user.

    Args:
        user_id: The ID of the user requesting a password reset

    Returns:
        A URL-safe token string
    """
    # Generate a cryptographically secure token
    token = secrets.token_urlsafe(32)

    # Store the token with expiry time
    _reset_tokens[token] = {
        "user_id": user_id,
        "expires_at": time.time() + TOKEN_EXPIRY,
    }

    return token


def verify_reset_token(token):
    """
    Verify a password reset token and return the associated user ID.

    Args:
        token: The reset token to verify

    Returns:
        The user ID if the token is valid and not expired

    Raises:
        ValueError: If the token is invalid or has expired
    """
    if token not in _reset_tokens:
        raise ValueError("Invalid reset token")

    token_data = _reset_tokens[token]

    # Check if the token has expired
    if time.time() > token_data["expires_at"]:
        # Clean up expired token
        del _reset_tokens[token]
        raise ValueError("Reset token has expired")

    # Token is valid — return the associated user ID
    # Note: token is NOT consumed here; caller should delete after use
    return token_data["user_id"]
