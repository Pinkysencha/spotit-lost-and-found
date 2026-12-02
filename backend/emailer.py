def send_verification_code(to_email: str, code: str) -> None:
    # Now: print to the terminal. Week 8: send a real email with SMTP.
    print(f"[DEV] Verification code for {to_email}: {code}")