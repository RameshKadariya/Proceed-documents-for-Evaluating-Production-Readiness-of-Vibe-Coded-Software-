import uuid

sessions = {}


class SessionManager:
    def create_session(self, user_data):
        session_id = str(uuid.uuid4())
        sessions[session_id] = user_data
        return session_id

    def get_session(self, session_id):
        return sessions.get(session_id)

    def destroy_session(self, session_id):
        if session_id in sessions:
            del sessions[session_id]
