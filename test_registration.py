
from auth import register_user

username = "vansh123"
password = "MyPassword@123"

success, message = register_user(username, password)

print(message)
