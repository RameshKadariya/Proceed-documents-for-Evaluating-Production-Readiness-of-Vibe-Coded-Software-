import uuid
import time


class SessionManager:
    """
    Manages user sessions using an in-memory dictionary store.
    Sessions are stored as {session_id: session_data} pairs.
    """

    def __init__(self, session_timeout=3600):
        # Dictionary to store active sessions
        self._sessions = {}
        # Session timeout in seconds (default 1 hour)
        self.session_timeout = session_timeout

    def create_session(self, user_data):
        """
        Create a new session for a user.

        Args:
            user_data: Dictionary containing user information to store in session

        Returns:
            The generated session ID string
        """
        # Generate a unique session ID
        session_id = str(uuid.uuid4())

        # Store session data with creation timestamp
        self._sessions[session_id] = {
            "data": user_data,
            "created_at": time.time(),
            "last_accessed": time.time(),
        }
        return session_id

    def get_session(self, session_id):
        """
        Retrieve session data by session ID.

        Args:
            session_id: The session identifier

        Returns:
            Session data dictionary, or None if not found or expired
        """
        session = self._sessions.get(session_id)
        if session is None:
            return None

        # Check if the session has expired
        if time.time() - session["last_accessed"] > self.session_timeout:
            # Remove expired session
            del self._sessions[session_id]
            return None

        # Update last accessed time
        session["last_accessed"] = time.time()
        return session["data"]

    def destroy_session(self, session_id):
        """
        Destroy a session by session ID.

        Args:
            session_id: The session identifier to remove

        Returns:
            True if the session was removed, False if it did not exist
        """
        if session_id in self._sessions:
            del self._sessions[session_id]
            return True
        return False
