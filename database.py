import mysql.connector
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection

def username_exists(username):
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT id FROM users WHERE username = %s"
    cursor.execute(query, (username,))

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result is not None


def insert_user(username, salt, password_hash):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO users (username, salt, password_hash)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (username, salt, password_hash))

    connection.commit()

    cursor.close()
    connection.close()


def get_user(username):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT id, username, salt, password_hash,
               failed_attempts, locked_until
        FROM users
        WHERE username = %s
    """

    cursor.execute(query, (username,))

    user = cursor.fetchone()

    cursor.close()
    connection.close()

    return user



def update_failed_attempts(user_id, attempts, locked_until=None):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE users
        SET failed_attempts = %s,
            locked_until = %s
        WHERE id = %s
    """

    cursor.execute(
        query,
        (attempts, locked_until, user_id)
    )

    connection.commit()

    cursor.close()
    connection.close()


def reset_failed_attempts(user_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE users
        SET failed_attempts = 0,
            locked_until = NULL
        WHERE id = %s
    """

    cursor.execute(query, (user_id,))

    connection.commit()

    cursor.close()
    connection.close()
