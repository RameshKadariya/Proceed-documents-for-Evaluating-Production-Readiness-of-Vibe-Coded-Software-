import hmac
import hashlib
import time
import base64
import struct


def generate_totp(secret, time_step=30, digits=6):
    """
    Generate a TOTP (Time-based One-Time Password) code.

    Args:
        secret: The shared secret key (base32-encoded string)
        time_step: The time window in seconds (default 30)
        digits: Number of digits in the OTP (default 6)

    Returns:
        A string representing the current TOTP code
    """
    # Decode the base32 secret
    key = base64.b32decode(secret.upper())

    # Calculate the current time counter
    counter = int(time.time() // time_step)

    # Pack the counter as an 8-byte big-endian integer
    counter_bytes = struct.pack(">Q", counter)

    # Compute HMAC-SHA1
    hmac_hash = hmac.new(key, counter_bytes, hashlib.sha1).digest()

    # Dynamic truncation
    offset = hmac_hash[-1] & 0x0F
    truncated = struct.unpack(">I", hmac_hash[offset:offset + 4])[0] & 0x7FFFFFFF

    # Generate the OTP
    otp = truncated % (10 ** digits)
    return str(otp).zfill(digits)


def verify_totp(secret, code, time_step=30, window=1):
    """
    Verify a TOTP code against a shared secret.

    Args:
        secret: The shared secret key (base32-encoded)
        code: The code provided by the user
        time_step: The time window in seconds
        window: Number of time steps to check before and after (drift tolerance)

    Returns:
        True if the code is valid within the time window, False otherwise
    """
    current_time = int(time.time() // time_step)

    # Check across the allowed time window to account for clock drift
    for delta in range(-window, window + 1):
        key = base64.b32decode(secret.upper())
        counter = current_time + delta
        counter_bytes = struct.pack(">Q", counter)
        hmac_hash = hmac.new(key, counter_bytes, hashlib.sha1).digest()
        offset = hmac_hash[-1] & 0x0F
        truncated = struct.unpack(">I", hmac_hash[offset:offset + 4])[0] & 0x7FFFFFFF
        otp = str(truncated % (10 ** 6)).zfill(6)

        if otp == str(code):
            return True

    return False
