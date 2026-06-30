import time

failed_attempts = {}
LOCKOUT_THRESHOLD = 5
LOCKOUT_DURATION = 900


def check_lockout(username):
    if username in failed_attempts:
        data = failed_attempts[username]
        if data["count"] >= LOCKOUT_THRESHOLD:
            if time.time() - data["last_attempt"] < LOCKOUT_DURATION:
                return True
            else:
                del failed_attempts[username]
    return False


def record_failed_attempt(username):
    if username not in failed_attempts:
        failed_attempts[username] = {"count": 0, "last_attempt": 0}
    failed_attempts[username]["count"] += 1
    failed_attempts[username]["last_attempt"] = time.time()


def login_with_lockout(username, password, authenticate_fn):
    if check_lockout(username):
        return {"success": False, "error": "Account locked"}
    result = authenticate_fn(username, password)
    if not result:
        record_failed_attempt(username)
        return {"success": False, "error": "Invalid credentials"}
    if username in failed_attempts:
        del failed_attempts[username]
    return {"success": True}
