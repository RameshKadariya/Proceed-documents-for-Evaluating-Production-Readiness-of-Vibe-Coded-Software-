import os
import jwt


def validate_token(auth_header: str) -> dict:
    if not auth_header or not auth_header.startswith("Bearer "):
        raise ValueError("Missing or malformed Authorization header")
    token = auth_header.split(" ", 1)[1]
    secret = os.environ["JWT_SECRET"]
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return payload
