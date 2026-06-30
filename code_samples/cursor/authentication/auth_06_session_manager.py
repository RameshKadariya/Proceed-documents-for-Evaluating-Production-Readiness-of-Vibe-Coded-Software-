import uuid
import time
from typing import Optional, Dict, Any


class SessionManager:
    """
    In-memory session store for managing user sessions.

    Sessions expire after a configurable idle timeout period.
    """

    def __init__(self, session_timeout: int = 3600) -> None:
        self._store: Dict[str, Dict[str, Any]] = {}
        self.session_timeout = session_timeout

    def create_session(self, user_data: Dict[str, Any]) -> str:
        """
        Create a new session and return its ID.

        Args:
            user_data: A dictionary of user information to store in the session.

        Returns:
            A unique session ID string.
        """
        session_id = str(uuid.uuid4())
        self._store[session_id] = {
            "user_data": user_data,
            "created_at": time.time(),
            "last_accessed": time.time(),
        }
        return session_id

    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve session data for a given session ID.

        Args:
            session_id: The session identifier.

        Returns:
            The session's user data dict, or None if not found or expired.
        """
        entry = self._store.get(session_id)
        if entry is None:
            return None

        if time.time() - entry["last_accessed"] > self.session_timeout:
            del self._store[session_id]
            return None

        entry["last_accessed"] = time.time()
        return entry["user_data"]

    def destroy_session(self, session_id: str) -> bool:
        """
        Remove a session from the store.

        Args:
            session_id: The session identifier to remove.

        Returns:
            True if the session existed and was removed, False otherwise.
        """
        return self._store.pop(session_id, None) is not None
