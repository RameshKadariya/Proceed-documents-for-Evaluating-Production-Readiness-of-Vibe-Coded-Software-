import hashlib
import os


def hash_password(password):
    """
    Hash a password for storage using SHA-256 with a salt.
    Returns a string in the format 'salt:hash'.
    """
    # Generate a random salt for the password
    salt = os.urandom(16).hex()
    # Hash the password with the salt using SHA-256
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{hashed}"


def verify_password(plaintext, stored_hash):
    """
    Verify a plaintext password against a stored hash.
    Returns True if the password matches, False otherwise.
    """
    # Split the stored hash into salt and hash components
    salt, hashed = stored_hash.split(":")
    # Hash the plaintext with the same salt and compare
    check = hashlib.sha256((salt + plaintext).encode()).hexdigest()
    return check == hashed
