
from auth import login_user
from database import reset_failed_attempts, get_user


username = "vansh123"

# Reset account before testing
user = get_user(username)
reset_failed_attempts(user["id"])

print("Starting lockout test...\n")

# Three incorrect attempts
for attempt in range(1, 4):

    success, message = login_user(
        username,
        "WrongPassword123"
    )

    print(f"Attempt {attempt}: {message}")


# Try correct password after lockout
success, message = login_user(
    username,
    "MyPassword@123"
)

print("\nCorrect password after lockout:")
print(message)
