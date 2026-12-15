# HMAC-SHA-256 Mini Payment Security System

## 1. Project Overview

This project demonstrates how **HMAC-SHA-256** protects API requests against tampering and how additional security mechanisms help prevent replay attacks.

We developed a mini online payment system using Python, Flask and SQLite to simulate secure payment requests between a client and a server.

The system also supports API testing through Postman.

### Security Features

- HMAC-SHA-256 request signing and verification.
- Detection of modified payment data.
- Replay attack detection using unique request IDs.
- Timestamp validation with a 5-minute validity window.
- SQLite database for storing previously used request IDs.
- HTTP API testing using Postman.

## 2. System Architecture

```text
       PAYMENT CLIENT
    (Python Requests / Postman)
              |
              |
       HTTP + HMAC-SHA-256
              |
              v
        FLASK API SERVER
       - HMAC Verification
       - Timestamp Validation
       - Replay Protection
              |
              v
        SQLITE DATABASE
       - Stores Request IDs
       - Detects Duplicates
```

## 3. Technologies Used

- Python 3.12
- Flask
- Requests
- HMAC-SHA-256
- SQLite
- Postman
- PowerShell

## 4. Project Structure

```text
payment-security-system/
│
├── app.py              # Flask API server
├── client.py           # Creates and sends signed requests
├── security.py         # HMAC generation and verification
├── database.py         # SQLite replay protection
├── attack_demo.py      # Payment tampering demonstration
├── replay_demo.py      # Replay attack demonstration
├── postman_helper.py   # Generates signed JSON for Postman
├── requirements.txt    # Python dependencies
├── payments.db         # SQLite database
├── demo_log.txt        # Client-side execution logs
├── server_log.txt      # Server-side execution logs
└── README.md           # Project documentation
```

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <YOUR-REPOSITORY-URL>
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

## 6. Running the Payment API

The project can be demonstrated using two PowerShell terminals.

### Terminal 1: Start the Flask API server

```powershell
python app.py
```

The API server will run at:

```text
http://127.0.0.1:5000
```

Keep this terminal running.

### Terminal 2: Run the Python demonstrations

**Test 1: Legitimate payment**

```powershell
python client.py
```

Expected: HTTP 200 — Accepted.

**Test 2: Payment tampering**

```powershell
python attack_demo.py
```

Expected: HTTP 401 — Invalid HMAC signature.

**Test 3: Replay attack**

```powershell
python replay_demo.py
```

Expected:
- First request: HTTP 200 — Accepted.
- Second request: HTTP 409 — Duplicate request ID.

## 7. Postman Integration and Testing

Postman allows us to test the Flask API independently without relying on the Python payment client to send requests.

### Step 1: Install Postman

Download Postman:

https://www.postman.com/downloads/

Install and open the application.

### Step 2: Generate a valid HMAC request

We use a Python helper script to generate a correctly signed payment request.

Run:

```powershell
python postman_helper.py
```

The script generates JSON containing:

- HTTP method
- API path
- Payment amount
- Timestamp
- Unique request ID
- HMAC signature

Copy the complete JSON output.

### Step 3: Configure Postman

Create a new HTTP request with the following settings:

| Setting | Value |
|---|---|
| Method | POST |
| URL | http://127.0.0.1:5000/api/payment/status |
| Body | raw |
| Format | JSON |

Paste the generated JSON into:

**Body → raw → JSON**

Click **Send**.

Expected result: HTTP 200 OK.

### Step 4: Test payment tampering

1. Keep the same Postman request.
2. Change the payment amount from `"150.00"` to `"1500.00"`.
3. Do not modify the HMAC signature.
4. Click Send.

Expected result:

**HTTP 401 — Invalid HMAC signature.**

This demonstrates that modifying signed payment data invalidates the HMAC signature.

### Step 5: Test replay protection

1. Restore the original payment amount.
2. Restore the original HMAC signature.
3. Keep the same request ID.
4. Click Send again.

Expected result:

**HTTP 409 — Duplicate request ID.**

This demonstrates that the server rejects previously processed requests.

### Postman Test Results

| Test | HTTP Status | Result |
|---|---:|---|
| Legitimate payment | 200 | Accepted |
| Modified payment amount | 401 | Rejected |
| Replayed request | 409 | Rejected |

**Important:** The generated request ID is stored in SQLite after successful processing. Therefore, use a newly generated request for a fresh legitimate-payment test.

## 8. How the Security Mechanisms Work

### HMAC-SHA-256

The client generates an HMAC signature using a shared secret and the canonical representation of the payment request.

The server independently generates the expected signature and compares it with the received signature using a secure comparison function.

If any signed field is modified, signature verification fails.

### Replay Attack

An attacker may resend an unchanged, previously valid request.

HMAC alone cannot prevent this because the original signature remains valid.

Our implementation addresses this using:

- Unique request IDs stored in SQLite.
- Duplicate request detection.
- Timestamp validation with a 5-minute validity window.

### Timestamp Validation

The server checks whether the request timestamp is within five minutes of its current UTC time.

Requests that are too old or too far in the future are rejected.

## 9. Security Test Results

| Security Test | Expected Result |
|---|---|
| Legitimate payment | HTTP 200 |
| Payment amount tampering | HTTP 401 |
| Replay before protection | HTTP 200 twice |
| Replay after protection | HTTP 200, then HTTP 409 |
| Expired timestamp | HTTP 401 |

## 10. Security Limitations

This project is an educational prototype, not a production-ready payment gateway.

- The shared secret is hardcoded for classroom testing.
- HTTPS/TLS is not implemented.
- The system does not process real financial transactions.
- SQLite is used for demonstration purposes.
- Production systems require secure secret management, atomic replay protection, secure transport and proper transaction processing.

HMAC provides integrity and authentication. It does not encrypt payment data.

## 11. References

1. RFC 2104 – HMAC: Keyed-Hashing for Message Authentication  
   https://www.rfc-editor.org/rfc/rfc2104

2. Python Documentation – HMAC  
   https://docs.python.org/3/library/hmac.html

3. Python Documentation – Hashlib  
   https://docs.python.org/3/library/hashlib.html

4. Flask Documentation  
   https://flask.palletsprojects.com/

5. Postman Documentation  
   https://learning.postman.com/

## 12. Team Information

**Course:** WIC3002 – Cryptography  
**Group:** G09  
**Project Topic:** HMAC-SHA-256: Protecting API Requests Against Changes and Replay

All team members contribute to the implementation, testing, security analysis and project presentation.

---

**Note:** This project is developed strictly for educational and demonstration purposes.