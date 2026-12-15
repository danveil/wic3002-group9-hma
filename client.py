
import requests
import uuid
from datetime import datetime, timezone
from security import generate_mac

SERVER_URL = "http://127.0.0.1:5000/api/payment/status"


def create_payment(amount):

    data = {
        "method": "POST",
        "path": "/api/payment/status",
        "amount": str(amount),
        "timestamp": datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        ),
        "request_id": str(uuid.uuid4())
    }

    # Generate HMAC signature
    data["mac"] = generate_mac(data)

    return data


def send_payment(data):

    print("\nSending payment request...")
    print("Amount:", data["amount"])
    print("Request ID:", data["request_id"])
    print("HMAC:", data["mac"])

    response = requests.post(
        SERVER_URL,
        json=data
    )

    print("\nServer Response:")
    print("HTTP Status:", response.status_code)
    print(response.json())


if __name__ == "__main__":

    payment = create_payment("150.00")

    send_payment(payment)
