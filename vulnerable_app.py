import sqlite3

# Simple vulnerable login system for secure coding review

def login(username, password):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    # Vulnerable SQL query
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"

    cursor.execute(query)
    result = cursor.fetchone()

    if result:
        print("Login successful")
    else:
        print("Invalid username or password")

    connection.close()


# Hardcoded admin credentials
admin_username = "admin"
admin_password = "admin123"

print("Simple Login System")

user = input("Enter username: ")
pwd = input("Enter password: ")

login(user, pwd)