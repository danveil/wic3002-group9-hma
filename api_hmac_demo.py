"""
WIC3002 Group 9 | HMAC-SHA-256: Protecting API Requests Against Changes and Replay
Fictional case: a shopping system receives payment-status requests over a network.
All data below is fake. The secret is a classroom test secret.

Run:   python api_hmac_demo.py                (all sections, pauses between steps)
       python api_hmac_demo.py --section 2    (only one section: 1, 2, 3 or 4)
       python api_hmac_demo.py --auto         (no pauses, for a quick check)

Sections:  1 = setup and settings
           2 = Task 1 (prepare, compute MAC) + valid check + changed amount
           3 = Task 3 (replay, then used-request-ID defence)
           4 = summary, limitation, improvement
"""

import hashlib
import hmac
import platform
import sys
import time
import uuid
from datetime import datetime, timezone

AUTO = "--auto" in sys.argv

# Classroom test secret shared by the shop client and the shop server.
SHARED_SECRET = b"wic3002-group9-classroom-test-secret"


def pause(msg="Press Enter to continue..."):
    if not AUTO:
        input(f"\n[{msg}]")


def banner(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------- helpers
def canonical_string(req):
    """Fields that the MAC covers, joined in a fixed order with newlines."""
    return "\n".join([
        req["method"],
        req["path"],
        req["amount"],
        req["timestamp"],
        req["request_id"],
    ])


def compute_mac(secret, req):
    return hmac.new(secret, canonical_string(req).encode("utf-8"), hashlib.sha256).hexdigest()


def make_request(method, path, amount):
    req = {
        "method": method,
        "path": path,
        "amount": amount,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "request_id": str(uuid.uuid4()),
    }
    req["mac"] = compute_mac(SHARED_SECRET, req)
    return req


def show_request(req):
    for k in ("method", "path", "amount", "timestamp", "request_id", "mac"):
        print(f"  {k:<11}: {req[k]}")


def mac_is_valid(req):
    expected = compute_mac(SHARED_SECRET, req)
    # compare_digest avoids timing leaks when comparing MACs
    return hmac.compare_digest(expected, req["mac"])


# Server 1: checks the MAC only (no replay protection)
def server_mac_only(req):
    return "ACCEPTED" if mac_is_valid(req) else "REJECTED (MAC invalid)"


# Server 2: checks the MAC AND remembers used request IDs
USED_REQUEST_IDS = set()


def server_with_replay_check(req):
    if not mac_is_valid(req):
        return "REJECTED (MAC invalid)"
    if req["request_id"] in USED_REQUEST_IDS:
        return "REJECTED (replay: request ID already used)"
    USED_REQUEST_IDS.add(req["request_id"])
    return "ACCEPTED"


# ---------------------------------------------------------------- demo
def section_1():
    banner("SECTION 1 | SETUP: tools and settings")
    print(f"Python version  : {sys.version.split()[0]}")
    print(f"Platform        : {platform.system()} {platform.release()}")
    print("Libraries       : hmac, hashlib (Python standard library)")
    print("Algorithm       : HMAC with SHA-256 (RFC 2104)")
    print(f"Secret (test)   : {SHARED_SECRET.decode()}  ({len(SHARED_SECRET)} bytes)")
    print("MAC covers      : method, path, amount, timestamp, request_id")
    print("MAC length      : 32 bytes = 64 hex characters")
    pause("End of section 1")


def section_2():
    banner("SECTION 2 | TASK 1: Prepare a request and compute its HMAC")
    original = make_request("POST", "/api/payment/status", "150.00")
    print("Canonical string that is authenticated:")
    for line in canonical_string(original).split("\n"):
        print(f"  | {line}")
    print("\nRequest as sent by the shop client:")
    show_request(original)
    pause("Next: server checks the unchanged request")

    banner("TASK 2a: Server checks the UNCHANGED request")
    print("MAC-only server result :", server_mac_only(original))
    pause("Next: attacker changes the amount")

    banner("TASK 2b: Attacker changes the amount but keeps the old MAC")
    tampered = dict(original)
    tampered["amount"] = "15000.00"
    print("Tampered request:")
    show_request(tampered)
    print("\nMAC-only server result :", server_mac_only(tampered))
    print("Recomputed MAC (what the server expects):", compute_mac(SHARED_SECRET, tampered))
    print("MAC that arrived                        :", tampered["mac"])
    print("They differ, so the change is detected.")
    pause("End of section 2")


def section_3():
    original = make_request("POST", "/api/payment/status", "150.00")
    banner("SECTION 3 | TASK 3a: Replay. Send the SAME unchanged request again")
    print("Request being sent:")
    show_request(original)
    time.sleep(1)
    print("\nFirst  delivery, MAC-only server :", server_mac_only(original))
    print("Second delivery, MAC-only server :", server_mac_only(original))
    print("The MAC is still valid, so the server cannot tell this is a resend.")
    pause("Next: add the used-request-ID check")

    banner("TASK 3b: Add a used-request-ID check")
    print("First  delivery, replay-aware server :", server_with_replay_check(original))
    print("Second delivery, replay-aware server :", server_with_replay_check(original))
    print("Used request IDs stored by server    :", sorted(USED_REQUEST_IDS))
    print("\nA brand new request with a new ID is still accepted:")
    fresh = make_request("POST", "/api/payment/status", "150.00")
    print("New request, replay-aware server     :", server_with_replay_check(fresh))
    pause("End of section 3")


def section_4():
    banner("SECTION 4 | SUMMARY")
    print("1. Unchanged request             -> MAC valid, accepted")
    print("2. Amount changed                -> MAC invalid, rejected")
    print("3. Same request resent           -> MAC still valid (HMAC alone cannot stop replay)")
    print("4. Used-request-ID check added   -> duplicate rejected")
    print("Limitation: the server must store IDs, and the shared secret must stay secret.")
    print("Improvement: also reject old timestamps and expire stored IDs after that window.")


SECTIONS = {"1": section_1, "2": section_2, "3": section_3, "4": section_4}


def main():
    if "--section" in sys.argv:
        n = sys.argv[sys.argv.index("--section") + 1]
        SECTIONS[n]()
    else:
        for f in SECTIONS.values():
            f()


if __name__ == "__main__":
    main()
