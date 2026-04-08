import datetime
import os

def log_activity(action, username, details, ip_address="Unknown"):
    os.makedirs("logs", exist_ok=True)
    
    log = f"""
Action: {action}
User: {username}
Time: {datetime.datetime.now()}
IP Address: {ip_address}
Details: {details}
-------------------------
"""
    with open("logs/user_activity.log", "a", encoding="utf-8") as f:
        f.write(log)

def log_evidence(username, case_id, description, filename, sha256, sha3, blake2b, result, ip_address="Unknown"):
    os.makedirs("logs", exist_ok=True)

    log = f"""
================ CHAIN OF CUSTODY RECORD ================
Case ID: {case_id}
Evidence Description: {description}
Action: IMMUTABLE_EVIDENCE_REGISTRATION
Investigating Officer: {username}
Time of Registration: {datetime.datetime.now()}
Originating IP Address: {ip_address}

--- Cryptographic Identity ---
Original File: {filename}
SHA256: {sha256}
SHA3-256: {sha3}
BLAKE2b: {blake2b}

--- Analytical Verdict ---
System Result: {result}
=========================================================
"""
    with open("logs/evidence.log", "a", encoding="utf-8") as f:
        f.write(log)

    # Also record everything in the main activity log
    log_activity("CHAIN_OF_CUSTODY_REGISTRATION", username, f"Case {case_id}: Registered {filename} - {description} - Result: {result}", ip_address)