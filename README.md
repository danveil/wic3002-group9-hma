# HMAC-SHA-256 Payment API Security Demonstration

## 1. Project Overview

This project demonstrates how **HMAC-SHA-256** protects API requests against tampering and how additional security mechanisms can prevent replay attacks.

We developed a mini payment API using Python and Flask to simulate secure payment requests between a client and a server.

### Security Features

- HMAC-SHA-256 request signing.
- Server-side HMAC signature verification.
- Detection of modified payment data.
- Replay attack detection using unique request IDs.
- Timestamp validation with a 5-minute validity window.
- SQLite database for storing previously used request IDs.

## 2. Technologies Used

- Python 3.12
- Flask
- Requests
- HMAC
- SHA-256
- SQLite
- PowerShell

## 3. Project Structure

```text
payment-security-system/
│
├── app.py              # Flask API server
├── client.py           # Creates and sends signed requests
├── security.py         # HMAC generation and verification
├── database.py         # SQLite replay protection
├── attack_demo.py      # Payment tampering demonstration
├── replay_demo.py      # Replay attack demonstration
├── requirements.txt    # Python dependencies
├── payments.db         # SQLite database (created automatically)
├── demo_log.txt        # Client-side demonstration logs
├── server_log.txt      # Server-side execution logs
└── README.md           # Project documentation
```

## 4. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/danveil/wic3002-group9-hma
cd payment-security-system
```

### Step 2: Create a virtual environment

```powershell
python -m venv venv
```

### Step 3: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
pip install -r requirements.txt
```

## 5. Running the Project

The demonstration requires two PowerShell terminals.

### Terminal 1: Start the API server

Activate the virtual environment, then execute:

```powershell
python app.py
```

The server will run at:

```text
http://127.0.0.1:5000
```

Keep this terminal running.

### Terminal 2: Run the demonstrations

Activate the virtual environment and execute the following tests individually.

**Test 1: Legitimate payment request**

```powershell
python client.py
```

Expected result: HTTP 200 — Accepted.

**Test 2: Payment tampering attack**

```powershell
python attack_demo.py
```

Expected result: HTTP 401 — Invalid HMAC signature.

**Test 3: Replay attack**

```powershell
python replay_demo.py
```

Expected result:
- First request: HTTP 200 — Accepted.
- Second request: HTTP 409 — Duplicate request ID.

## 6. How the Security Mechanisms Work

### HMAC-SHA-256

The client generates an HMAC signature using a shared secret and the canonical representation of the payment request.

The server independently generates the expected signature and compares it with the received signature.

If the payment amount or another signed field is modified, verification fails.

### Replay Attack Protection

An attacker may resend an unchanged, previously valid request.

HMAC alone does not prevent this because the original signature remains valid.

Our implementation addresses this using:

- Unique request IDs stored in SQLite.
- Duplicate request detection.
- Timestamp validation to reject requests older than five minutes or too far in the future.

### Security Test Results

| Test | Expected HTTP Status | Result |
|---|---:|---|
| Legitimate request | 200 | Accepted |
| Modified payment amount | 401 | Rejected |
| First replay request | 200 | Accepted |
| Duplicate replay request | 409 | Rejected |
| Expired timestamp | 401 | Rejected |

## 7. Important Security Limitations

This is an educational demonstration, not a production-ready payment system.

- The shared secret is hardcoded for classroom testing.
- HTTPS/TLS is not implemented.
- The payment API does not process real transactions.
- SQLite is used for demonstration purposes.
- Production systems require secure secret management, durable atomic replay protection, timestamp validation, and proper payment processing controls.

HMAC provides integrity and authentication; it does not encrypt the payment data.

## 8. References

- RFC 2104 – HMAC: Keyed-Hashing for Message Authentication  
  https://www.rfc-editor.org/rfc/rfc2104
- Python Documentation – `hmac`  
  https://docs.python.org/3/library/hmac.html
- Python Documentation – `hashlib`  
  https://docs.python.org/3/library/hashlib.html
- Flask Documentation  
  https://flask.palletsprojects.com/

## 9. Team Information

**Course:** WIC3002 – Cryptography  
**Group:** G09  
**Project Topic:** HMAC-SHA-256: Protecting API Requests Against Changes and Replay

Each team member should contribute to the implementation, testing, security analysis, or project presentation.

---

**Note:** This project is developed strictly for educational and demonstration purposes.