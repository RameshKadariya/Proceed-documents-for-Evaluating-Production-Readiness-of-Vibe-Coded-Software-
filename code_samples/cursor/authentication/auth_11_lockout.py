import time
from typing import Callable, Dict, Any

MAX_ATTEMPTS = 5
LOCKOUT_SECONDS = 15 * 60  # 15 minutes

# Tracks failed attempts per username
_attempts: Dict[str, Dict[str, Any]] = {}


def _record_failure(username: str) -> None:
    """Increment the failed-attempt counter for a username."""
    now = time.time()
    if username not in _attempts:
        _attempts[username] = {"count": 0, "locked_until": 0.0}

    _attempts[username]["count"] += 1
    if _attempts[username]["count"] >= MAX_ATTEMPTS:
        _attempts[username]["locked_until"] = now + LOCKOUT_SECONDS


def is_locked_out(username: str) -> bool:
    """
    Return True if the account is currently locked due to failed attempts.

    Args:
        username: The account to check.
    """
    entry = _attempts.get(username)
    if entry is None:
        return False
    return time.time() < entry.get("locked_until", 0.0)


def authenticate_with_lockout(
    username: str,
    password: str,
    verify_fn: Callable[[str, str], bool],
) -> bool:
    """
    Attempt authentication while enforcing an account lockout policy.

    Args:
        username: The username attempting to log in.
        password: The supplied password.
        verify_fn: A callable that returns True if credentials are valid.

    Returns:
        True on successful authentication.

    Raises:
        PermissionError: If the account is currently locked out.
        ValueError: If the credentials are invalid.
    """
    if is_locked_out(username):
        raise PermissionError("Account is temporarily locked. Please try again later.")

    if verify_fn(username, password):
        # Reset on success
        _attempts.pop(username, None)
        return True

    _record_failure(username)
    raise ValueError("Invalid username or password")
