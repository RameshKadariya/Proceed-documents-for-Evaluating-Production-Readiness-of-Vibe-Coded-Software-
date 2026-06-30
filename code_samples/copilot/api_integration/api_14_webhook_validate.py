import hmac
import hashlib


# Shared secret used to sign webhook payloads
WEBHOOK_SECRET = "my_webhook_shared_secret_key"


def validate_webhook_signature(raw_body, signature_header):
    """
    Validate an incoming webhook payload by verifying its HMAC signature.

    Args:
        raw_body: The raw request body bytes
        signature_header: The value of the signature header from the webhook provider
                          (expected format: 'sha256=<hex_digest>')

    Returns:
        True if the signature is valid, False otherwise
    """
    if not signature_header:
        return False

    # Extract the algorithm prefix and the provided signature
    if "=" in signature_header:
        algorithm, provided_signature = signature_header.split("=", 1)
    else:
        provided_signature = signature_header
        algorithm = "sha256"

    # Compute the expected HMAC signature
    expected_mac = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"),
        msg=raw_body if isinstance(raw_body, bytes) else raw_body.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).hexdigest()

    # Use constant-time comparison to prevent timing attacks
    return hmac.compare_digest(expected_mac, provided_signature)
