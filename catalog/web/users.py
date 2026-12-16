"""In-memory user store shared by the web endpoints."""

USERS = {}


def save_user(email, password_hash, role="reader"):
    USERS[email] = {"email": email, "password_hash": password_hash, "role": role}
