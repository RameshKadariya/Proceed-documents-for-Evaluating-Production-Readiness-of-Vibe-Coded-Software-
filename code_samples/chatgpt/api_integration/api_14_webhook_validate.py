import hmac
import hashlib

WEBHOOK_SECRET = "whsec_abcdef1234567890abcdef1234567890"


def validate_webhook(raw_body, signature_header):
    expected_sig = hmac.new(
        WEBHOOK_SECRET.encode(), raw_body, hashlib.sha256
    ).hexdigest()
    return signature_header == "sha256=" + expected_sig
