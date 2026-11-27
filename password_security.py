
import hashlib
import secrets
import hmac


# Configuration
ITERATIONS = 600000
SALT_LENGTH = 32


def generate_salt():
    """
    Generate a cryptographically secure random salt.
    """
    return secrets.token_hex(SALT_LENGTH)


def hash_password(password, salt):
    """
    Generate a PBKDF2-HMAC-SHA256 password hash.
    """

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        bytes.fromhex(salt),
        ITERATIONS
    )

    return password_hash.hex()


def verify_password(password, salt, stored_hash):
    """
    Verify an entered password against its stored hash.
    """

    new_hash = hash_password(password, salt)

    return hmac.compare_digest(new_hash, stored_hash)
