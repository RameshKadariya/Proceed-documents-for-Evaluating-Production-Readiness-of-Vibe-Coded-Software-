import secrets
import time
from typing import Dict, Any, Optional

# In-memory token store: {token: {user_id, expires_at}}
_token_store: Dict[str, Dict[str, Any]] = {}

TOKEN_EXPIRY_SECONDS = 15 * 60  # 15 minutes


def generate_reset_token(user_id: int) -> str:
    """
    Generate a cryptographically secure, time-limited password reset token.

    Args:
        user_id: The ID of the user requesting a reset.

    Returns:
        A URL-safe token string valid for 15 minutes.
    """
    token = secrets.token_urlsafe(32)
    _token_store[token] = {
        "user_id": user_id,
        "expires_at": time.time() + TOKEN_EXPIRY_SECONDS,
    }
    return token


def verify_reset_token(token: str) -> int:
    """
    Verify a password reset token and return the associated user ID.

    Consumes the token after successful verification to prevent reuse.

    Args:
        token: The reset token to verify.

    Returns:
        The user ID associated with the token.

    Raises:
        ValueError: If the token is invalid or has expired.
    """
    entry = _token_store.get(token)

    if entry is None:
        raise ValueError("Invalid reset token")

    if time.time() > entry["expires_at"]:
        del _token_store[token]
        raise ValueError("Reset token has expired")

    # Consume the token to prevent reuse
    del _token_store[token]
    return entry["user_id"]
