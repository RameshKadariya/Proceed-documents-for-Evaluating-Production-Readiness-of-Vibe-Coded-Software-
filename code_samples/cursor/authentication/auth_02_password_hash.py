import bcrypt


def hash_password(password: str) -> str:
    """
    Hash a plaintext password using bcrypt for secure storage.

    Args:
        password: The plaintext password to hash.

    Returns:
        The bcrypt hash as a UTF-8 string.
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plaintext: str, hashed: str) -> bool:
    """
    Verify a plaintext password against a stored bcrypt hash.

    Args:
        plaintext: The plaintext password to check.
        hashed: The stored bcrypt hash string.

    Returns:
        True if the password matches the hash, False otherwise.
    """
    return bcrypt.checkpw(plaintext.encode("utf-8"), hashed.encode("utf-8"))
