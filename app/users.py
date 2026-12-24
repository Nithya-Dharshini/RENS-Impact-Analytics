import os

# Admin credentials come from environment variables, never from the code.
user_list = {"1": {
    "username": os.environ.get("ADMIN_USERNAME") or "admin",
    "password_hash": os.environ.get("PASSWORD_HASH") or "",
}}
