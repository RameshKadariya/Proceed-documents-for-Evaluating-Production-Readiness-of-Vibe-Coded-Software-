import hashlib
import hmac
import os
import base64


def hash_password(password: str) -> tuple[str, str]:
    """Returns (hash_hex, salt_hex). Store both."""
    salt = os.urandom(32)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 260000)
    return digest.hex(), salt.hex()


def verify_password(plaintext: str, stored_hash: str, salt_hex: str) -> bool:
    salt = bytes.fromhex(salt_hex)
    candidate = hashlib.pbkdf2_hmac("sha256", plaintext.encode(), salt, 260000).hex()
    return hmac.compare_digest(candidate, stored_hash)
