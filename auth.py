
from database import username_exists, insert_user, get_user
from password_security import verify_password

from password_security import (
    generate_salt,
    hash_password
)


def register_user(username, password):

    # Step 1: Check whether username exists
    if username_exists(username):
        return False, "Username already exists!"

    # Step 2: Generate random salt
    salt = generate_salt()

    # Step 3: Generate password hash
    password_hash = hash_password(password, salt)

    # Step 4: Store details in MySQL
    insert_user(username, salt, password_hash)

    return True, "Registration successful!"




from datetime import datetime, timedelta

from database import (
    get_user,
    update_failed_attempts,
    reset_failed_attempts
)

from password_security import verify_password


MAX_ATTEMPTS = 3
LOCKOUT_MINUTES = 5


def login_user(username, password):

    # Step 1: Retrieve user
    user = get_user(username)

    if user is None:
        return False, "User does not exist!"

    # Step 2: Check whether account is locked
    if user["locked_until"] is not None:

        if datetime.now() < user["locked_until"]:
            return False, "Account is locked! Try again later."

        # Lockout period has expired
        reset_failed_attempts(user["id"])

    # Step 3: Verify password
    is_valid = verify_password(
        password,
        user["salt"],
        user["password_hash"]
    )

    # Step 4: Successful login
    if is_valid:

        reset_failed_attempts(user["id"])

        return True, "Login successful!"

    # Step 5: Incorrect password
    attempts = user["failed_attempts"] + 1

    # Step 6: Lock account after three failures
    if attempts >= MAX_ATTEMPTS:

        locked_until = datetime.now() + timedelta(
            minutes=LOCKOUT_MINUTES
        )

        update_failed_attempts(
            user["id"],
            attempts,
            locked_until
        )

        return False, "Account locked for 5 minutes!"

    # Step 7: Save failed attempt count
    update_failed_attempts(
        user["id"],
        attempts
    )

    remaining = MAX_ATTEMPTS - attempts

    return False, (
        f"Incorrect password! "
        f"{remaining} attempts remaining."
    )
