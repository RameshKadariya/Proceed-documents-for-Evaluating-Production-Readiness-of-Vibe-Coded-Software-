import hmac
import hashlib
import time
import base64
import struct


def _hotp(key: bytes, counter: int, digits: int = 6) -> str:
    """Compute an HOTP value for the given key and counter."""
    msg = struct.pack(">Q", counter)
    h = hmac.new(key, msg, hashlib.sha1).digest()
    offset = h[-1] & 0x0F
    code = struct.unpack(">I", h[offset : offset + 4])[0] & 0x7FFFFFFF
    return str(code % (10 ** digits)).zfill(digits)


def generate_totp(secret: str, time_step: int = 30, digits: int = 6) -> str:
    """
    Generate a TOTP code for the current time window.

    Args:
        secret: The base32-encoded shared secret.
        time_step: Duration of each time window in seconds (default 30).
        digits: Number of digits in the generated code (default 6).

    Returns:
        The current TOTP code as a zero-padded string.
    """
    key = base64.b32decode(secret.upper())
    counter = int(time.time() // time_step)
    return _hotp(key, counter, digits)


def verify_totp(secret: str, code: str, time_step: int = 30, window: int = 1) -> bool:
    """
    Verify a TOTP code, allowing for a small clock skew window.

    Args:
        secret: The base32-encoded shared secret.
        code: The six-digit code provided by the user.
        time_step: Duration of each time window in seconds.
        window: Number of adjacent time windows to accept (drift tolerance).

    Returns:
        True if the code is valid within the allowed window, False otherwise.
    """
    key = base64.b32decode(secret.upper())
    current_counter = int(time.time() // time_step)

    for delta in range(-window, window + 1):
        expected = _hotp(key, current_counter + delta)
        if hmac.compare_digest(expected, str(code).zfill(6)):
            return True

    return False
