import hmac
import hashlib
import os


WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "")


def validate_webhook_signature(raw_body: bytes, signature_header: str) -> bool:
    """
    Verify an incoming webhook payload against its HMAC-SHA256 signature.

    Args:
        raw_body: The raw request body bytes.
        signature_header: The signature header value from the provider,
                          in 'sha256=<hex>' format.

    Returns:
        True if the signature matches; False otherwise.
    """
    if not signature_header or not WEBHOOK_SECRET:
        return False

    # Extract the hex digest after 'sha256='
    parts = signature_header.split("=", 1)
    provided_digest = parts[1] if len(parts) == 2 else parts[0]

    key = WEBHOOK_SECRET.encode("utf-8")
    expected_digest = hmac.new(key, raw_body, hashlib.sha256).hexdigest()

    return hmac.compare_digest(expected_digest, provided_digest)
