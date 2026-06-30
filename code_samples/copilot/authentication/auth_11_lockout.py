import time

# In-memory store tracking failed login attempts per username
# Format: {username: {"count": int, "first_failed": float, "locked_until": float}}
_failed_attempts = {}

# Configuration constants
MAX_ATTEMPTS = 5
LOCKOUT_DURATION = 15 * 60  # 15 minutes in seconds


def record_failed_attempt(username):
    """Record a failed login attempt for a username."""
    now = time.time()
    if username not in _failed_attempts:
        _failed_attempts[username] = {"count": 0, "first_failed": now, "locked_until": 0}

    _failed_attempts[username]["count"] += 1

    # Lock the account after reaching the maximum attempts
    if _failed_attempts[username]["count"] >= MAX_ATTEMPTS:
        _failed_attempts[username]["locked_until"] = now + LOCKOUT_DURATION


def is_locked_out(username):
    """
    Check if a username is currently locked out due to too many failed attempts.

    Args:
        username: The username to check

    Returns:
        True if the account is locked, False otherwise
    """
    if username not in _failed_attempts:
        return False

    attempt_data = _failed_attempts[username]

    # Check if the lockout period has passed
    if time.time() < attempt_data.get("locked_until", 0):
        return True

    return False


def authenticate_with_lockout(username, password, verify_fn):
    """
    Attempt to authenticate a user, respecting account lockout policy.

    Args:
        username: The username attempting to log in
        password: The provided password
        verify_fn: A callable that returns True if credentials are valid

    Returns:
        True on successful authentication

    Raises:
        PermissionError: If the account is locked out
        ValueError: If credentials are invalid
    """
    # Check for lockout before attempting authentication
    if is_locked_out(username):
        raise PermissionError(
            f"Account locked. Please try again after {LOCKOUT_DURATION // 60} minutes."
        )

    # Attempt to verify the credentials
    if verify_fn(username, password):
        # Reset failed attempts on successful login
        if username in _failed_attempts:
            del _failed_attempts[username]
        return True
    else:
        record_failed_attempt(username)
        raise ValueError("Invalid username or password")
