
from flask import Flask, request, jsonify
from datetime import datetime, timezone

from security import verify_mac
from database import init_db, request_already_used

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "system": "Mini Payment API",
        "status": "running"
    })


@app.route("/api/payment/status", methods=["POST"])
def payment_status():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    required = [
        "method", "path", "amount",
        "timestamp", "request_id", "mac"
    ]

    if any(not isinstance(data.get(k), str) or not data[k]
           for k in required):
        return jsonify({"error": "Missing or invalid fields"}), 400

    if data["method"] != "POST" or data["path"] != request.path:
        return jsonify({"error": "Invalid request details"}), 400

    print("\n--- Incoming Payment Request ---")
    print("Amount:", data["amount"])
    print("Request ID:", data["request_id"])

    # 1. Verify HMAC signature
    if not verify_mac(data):
        print("HMAC verification: FAILED")
        return jsonify({
            "status": "rejected",
            "reason": "Invalid HMAC signature"
        }), 401

    print("HMAC verification: SUCCESS")

    # 2. Validate timestamp (5-minute window)
    try:
        request_time = datetime.strptime(
            data["timestamp"], "%Y-%m-%dT%H:%M:%SZ"
        ).replace(tzinfo=timezone.utc)

        age = abs(
            (datetime.now(timezone.utc) - request_time).total_seconds()
        )

        if age > 300:
            return jsonify({
                "status": "rejected",
                "reason": "Request timestamp expired"
            }), 401

    except ValueError:
        return jsonify({
            "error": "Invalid timestamp"
        }), 400

    # 3. Prevent replay attacks
    if request_already_used(data["request_id"]):
        print("Replay attack detected!")
        return jsonify({
            "status": "rejected",
            "reason": "Duplicate request ID"
        }), 409

    # 4. Accept legitimate payment request
    return jsonify({
        "status": "accepted",
        "message": "Valid payment request",
        "amount": data["amount"]
    }), 200


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
