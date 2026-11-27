
from auth import login_user

username = "vansh123"

# Test correct password
success, message = login_user(
    username,
    "MyPassword@123"
)

print("Correct Password Test:", message)

# Test incorrect password
success, message = login_user(
    username,
    "WrongPassword123"
)

print("Incorrect Password Test:", message)

# Test unknown username
success, message = login_user(
    "unknown_user",
    "SomePassword123"
)

print("Unknown User Test:", message)
