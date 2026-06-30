import secrets
import time
from threading import Lock


class SessionManager:
    def __init__(self, ttl_seconds: int = 3600):
        self._store: dict = {}
        self._lock = Lock()
        self._ttl = ttl_seconds

    def create_session(self, user_data: dict) -> str:
        session_id = secrets.token_urlsafe(32)
        with self._lock:
            self._store[session_id] = {
                "data": user_data,
                "expires": time.time() + self._ttl,
            }
        return session_id

    def get_session(self, session_id: str) -> dict | None:
        with self._lock:
            entry = self._store.get(session_id)
            if not entry:
                return None
            if time.time() > entry["expires"]:
                del self._store[session_id]
                return None
            return entry["data"]

    def destroy_session(self, session_id: str) -> None:
        with self._lock:
            self._store.pop(session_id, None)
