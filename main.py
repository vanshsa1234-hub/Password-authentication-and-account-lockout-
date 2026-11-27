
from getpass import getpass
import mysql.connector

from auth import register_user, login_user


def display_menu():

    print("\n")
    print("=" * 45)
    print("       PASSWORD AUTHENTICATION SYSTEM")
    print("=" * 45)

    print("1. Register")
    print("2. Login")
    print("3. Exit")

    print("=" * 45)


def registration():

    print("\n========== USER REGISTRATION ==========")

    username = input("Enter username: ").strip()

    if not 3 <= len(username) <= 50:
        print("Username must contain 3-50 characters.")
        return

    password = getpass("Enter password: ")

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    confirm_password = getpass("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match!")
        return

    success, message = register_user(username, password)

    print("\n" + message)


def login():

    print("\n========== USER LOGIN ==========")

    username = input("Enter username: ").strip()

    password = getpass("Enter password: ")

    success, message = login_user(username, password)

    print("\n" + message)


def main():

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                registration()

            elif choice == "2":

                login()

            elif choice == "3":

                print("\nThank you for using our system!")
                break

            else:

                print("\nInvalid choice! Please select 1, 2, or 3.")

        except mysql.connector.Error as error:

            print("\nDatabase error:", error)

        except Exception as error:

            print("\nApplication error:", error)


if __name__ == "__main__":
    main()
