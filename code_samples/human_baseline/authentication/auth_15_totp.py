import hmac
import hashlib
import struct
import time
import base64


def _hotp(key: bytes, counter: int) -> str:
    counter_bytes = struct.pack(">Q", counter)
    h = hmac.new(key, counter_bytes, hashlib.sha1).digest()
    offset = h[-1] & 0x0F
    code = struct.unpack(">I", h[offset: offset + 4])[0] & 0x7FFFFFFF
    return str(code % 1_000_000).zfill(6)


def generate_totp(secret: str, interval: int = 30) -> str:
    key = base64.b32decode(secret.upper())
    counter = int(time.time()) // interval
    return _hotp(key, counter)


def verify_totp(secret: str, code: str, interval: int = 30, window: int = 1) -> bool:
    key = base64.b32decode(secret.upper())
    counter = int(time.time()) // interval
    for delta in range(-window, window + 1):
        if hmac.compare_digest(_hotp(key, counter + delta), code):
            return True
    return False
