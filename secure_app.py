import sqlite3
import hashlib
import getpass

# Secure login system for secure coding review

def hash_password(password):
    """
    Converts plain text password into a SHA-256 hash.
    In real-world systems, bcrypt or Argon2 is recommended.
    """
    return hashlib.sha256(password.encode()).hexdigest()


def login(username, password):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    # Secure SQL query using parameterized query
    query = "SELECT * FROM users WHERE username = ? AND password = ?"

    hashed_password = hash_password(password)

    cursor.execute(query, (username, hashed_password))
    result = cursor.fetchone()

    if result:
        print("Login successful")
    else:
        print("Invalid username or password")

    connection.close()


print("Secure Login System")

user = input("Enter username: ")
pwd = getpass.getpass("Enter password: ")

login(user, pwd)