import time
from threading import Lock

_attempts: dict = {}
_lock = Lock()
THRESHOLD = 5
LOCKOUT_SECS = 900


def is_locked(username: str) -> bool:
    with _lock:
        entry = _attempts.get(username)
        if not entry:
            return False
        if entry["count"] >= THRESHOLD:
            if time.time() - entry["first_failure"] < LOCKOUT_SECS:
                return True
            del _attempts[username]
        return False


def record_failure(username: str) -> None:
    with _lock:
        if username not in _attempts:
            _attempts[username] = {"count": 0, "first_failure": time.time()}
        _attempts[username]["count"] += 1


def clear_failures(username: str) -> None:
    with _lock:
        _attempts.pop(username, None)


def login_with_lockout(username: str, password: str, authenticate_fn) -> dict:
    if is_locked(username):
        return {"success": False, "error": "Account temporarily locked"}
    if authenticate_fn(username, password):
        clear_failures(username)
        return {"success": True}
    record_failure(username)
    return {"success": False, "error": "Invalid credentials"}
