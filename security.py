
import hashlib
import hmac

# Classroom testing secret
SHARED_SECRET = b"wic3002-group9-test-secret"


def canonical_string(data):
    fields = [
        data["method"],
        data["path"],
        data["amount"],
        data["timestamp"],
        data["request_id"]
    ]

    return "\n".join(fields)


def generate_mac(data):
    message = canonical_string(data).encode("utf-8")

    return hmac.new(
        SHARED_SECRET,
        message,
        hashlib.sha256
    ).hexdigest()


def verify_mac(data):
    expected_mac = generate_mac(data)

    return hmac.compare_digest(
        expected_mac,
        data.get("mac", "")
    )
