"""SRA-11: Log in with an RTU account (only RTU emails allowed)."""
from datetime import datetime, timedelta

ALLOWED_DOMAINS = ("@edu.rtu.lv", "@rtu.lv")
SESSION_TIMEOUT = timedelta(minutes=30)


def can_sign_in(email):
    return email.lower().endswith(ALLOWED_DOMAINS)


def session_expired(last_action, now=None):
    now = now or datetime.now()
    return now - last_action > SESSION_TIMEOUT


if __name__ == "__main__":
    print(can_sign_in("student@edu.rtu.lv"))
    print(can_sign_in("someone@gmail.com"))
