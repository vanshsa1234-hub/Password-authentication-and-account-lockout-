
from password_security import (
    generate_salt,
    hash_password,
    verify_password
)

password = "MyPassword@123"

# Generate salt
salt = generate_salt()

# Generate password hash
stored_hash = hash_password(password, salt)

print("Original Password:", password)
print("Generated Salt:", salt)
print("Generated Hash:", stored_hash)

# Test correct password
print("\nCorrect Password:",
      verify_password(password, salt, stored_hash))

# Test incorrect password
print("Incorrect Password:",
      verify_password("WrongPassword123", salt, stored_hash))
