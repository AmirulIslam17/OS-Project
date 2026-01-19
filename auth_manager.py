import json
import time
import os
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

USERS_DB_FILE = 'users.json'
MAX_FAILED_ATTEMPTS = 3
LOCKOUT_DURATION = 300  # 5 minutes

ph = PasswordHasher()

def load_users():
    if not os.path.exists(USERS_DB_FILE):
        return {}
    try:
        with open(USERS_DB_FILE, 'r') as f:
            data = json.load(f)
            return data.get('users', {})
    except json.JSONDecodeError:
        return {}

def save_users(users):
    with open(USERS_DB_FILE, 'w') as f:
        json.dump({"users": users}, f, indent=4)

def register_user(username, password, role='USER'):
    users = load_users()
    if username in users:
        return False, "User already exists."

    hashed_password = ph.hash(password)
    users[username] = {
        'password': hashed_password,
        'role': role,
        'failed_attempts': 0,
        'lockout_time': 0
    }
    save_users(users)
    return True, "User registered successfully."

def login(username, password):
    users = load_users()
    if username not in users:
        return False, "Invalid credentials."

    user = users[username]

    # Check lockout
    current_time = time.time()
    if user.get('lockout_time', 0) > current_time:
        remaining = int(user['lockout_time'] - current_time)
        return False, f"Account locked. Try again in {remaining} seconds."

    try:
        ph.verify(user['password'], password)
        # Reset failed attempts on success
        if user.get('failed_attempts', 0) > 0:
            user['failed_attempts'] = 0
            user['lockout_time'] = 0
            save_users(users)
        return True, user['role']
    except VerifyMismatchError:
        # Handle failed attempt
        user['failed_attempts'] = user.get('failed_attempts', 0) + 1
        if user['failed_attempts'] >= MAX_FAILED_ATTEMPTS:
            user['lockout_time'] = current_time + LOCKOUT_DURATION
            msg = f"Too many failed attempts. Account locked for {LOCKOUT_DURATION} seconds."
        else:
            msg = "Invalid credentials."
        save_users(users)
        return False, msg

def get_user_role(username):
    users = load_users()
    return users.get(username, {}).get('role')
