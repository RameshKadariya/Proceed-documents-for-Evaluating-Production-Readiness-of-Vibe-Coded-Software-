import hmac
import hashlib
import time
import struct
import base64


def generate_totp(secret, interval=30):
    key = base64.b32decode(secret.upper())
    counter = int(time.time()) // interval
    counter_bytes = struct.pack(">Q", counter)
    h = hmac.new(key, counter_bytes, hashlib.sha1).digest()
    offset = h[-1] & 0x0F
    code = struct.unpack(">I", h[offset : offset + 4])[0] & 0x7FFFFFFF
    return str(code % 1000000).zfill(6)


def verify_totp(secret, code, interval=30):
    expected = generate_totp(secret, interval)
    return code == expected
