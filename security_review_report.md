# Secure Coding Review Report

## Project Title

CodeAlpha Secure Coding Review

## Objective

The objective of this task is to perform a secure coding review on a Python-based login application, identify security vulnerabilities, and suggest remediation steps to improve code security.

## Application Reviewed

- Programming Language: Python
- Application Type: Simple Login System
- Files Reviewed:
  - vulnerable_app.py
  - secure_app.py

## Review Method

The secure coding review was performed using:

1. Manual code inspection
2. Static code analysis using Bandit

Bandit was used to scan the Python source code and identify possible security vulnerabilities.

## Vulnerable Code Review

The file `vulnerable_app.py` was reviewed first. The application contains a basic login function that accepts a username and password from the user and checks them against a SQLite database.

### Finding 1: SQL Injection Vulnerability

**Location:** `vulnerable_app.py`

The vulnerable application builds an SQL query by directly joining user input into the query string.

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"

Risk
This can allow an attacker to manipulate the SQL query by entering malicious input. For example, an attacker could attempt to bypass authentication using SQL injection payloads.

Recommendation
    -Use parameterized queries instead of string concatenation.

Secure example:

query = "SELECT * FROM users WHERE username = ? AND password = ?"
cursor.execute(query, (username, hashed_password))


Finding 2: Hardcoded Password

Location: vulnerable_app.py

The vulnerable application contains hardcoded admin credentials.

admin_username = "admin"
admin_password = "admin123"

Risk
Hardcoded credentials are dangerous because anyone with access to the source code can view the username and password. If the code is uploaded to GitHub, the credentials may be exposed publicly.

Recommendation
    - Do not store passwords directly inside the source code. Use environment variables, secure configuration files, or a database with hashed  passwords.


Finding 3: Plain Text Password Handling

The vulnerable application handles passwords as plain text.

Risk
If passwords are stored or processed in plain text, attackers can easily read them if the database or source code is exposed.

Recommendation

    - Passwords should be hashed before storage and comparison. In this project, SHA-256 hashing was used for demonstration purposes.
    - For real-world applications, stronger password hashing algorithms such as bcrypt or Argon2 are recommended.

Secure Code Improvements

The file secure_app.py includes the following improvements:

    -Used parameterized SQL queries
    -Removed hardcoded password values
    -Added password hashing using SHA-256
    -Used getpass to hide password input in the terminal
    -Reduced security issues detected by Bandit
    -Static Analysis Results
    -Vulnerable Application Scan

Bandit detected the following issues in vulnerable_app.py:

Possible SQL injection through string-based query construction
Possible hardcoded password string
Secure Application Scan

Bandit scan result for secure_app.py:

No issues identified.

This shows that the secure version improved the security of the application.

Screenshots
    :- Bandit Vulnerable Scan Findings

    :- Bandit Vulnerable Scan Summary

    :- Bandit Secure Scan Result

Best Practices for Secure Coding
    :-Validate and sanitize user input
    :-Use parameterized queries for database operations
    :-Do not hardcode passwords or secret keys
    :-Store passwords using strong hashing algorithms
    :-Avoid displaying sensitive information in error messages
    :-Use secure libraries and keep dependencies updated
    :-Perform regular static code analysis
    :-Follow the principle of least privilege


Conclusion

The secure coding review identified important vulnerabilities in the original Python login application, including SQL injection risk and hardcoded password usage.
After applying secure coding practices, the improved version passed the Bandit static security scan with no issues identified.

This task helped me understand how secure coding practices can reduce security risks in software applications.