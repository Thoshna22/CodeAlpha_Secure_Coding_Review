# CodeAlpha Secure Coding Review

## Project Overview

This project was completed as part of the CodeAlpha Cyber Security Internship.

The purpose of this task is to perform a secure coding review on a Python application, identify security vulnerabilities, and provide recommendations for safer code.

## Task Objective

- Select a programming language and application to audit
- Perform a code review to identify security vulnerabilities
- Use a static analysis tool and manual inspection
- Provide recommendations and best practices for secure coding
- Document findings and remediation steps

## Application Reviewed

A simple Python login application was selected for the secure coding review.

The project contains two versions:

- `vulnerable_app.py` - intentionally vulnerable login application
- `secure_app.py` - improved secure version of the application

## Tools Used

- Python
- SQLite
- Bandit
- VS Code

## Vulnerabilities Identified

The following vulnerabilities were identified in the vulnerable application:

1. SQL Injection vulnerability
2. Hardcoded password
3. Plain text password handling

## Security Improvements Applied

The secure version includes the following improvements:

- Used parameterized SQL queries
- Removed hardcoded password values
- Added password hashing using SHA-256
- Used hidden password input with `getpass`
- Verified the secure version using Bandit

## Static Analysis

Bandit was used to scan both Python files.

### Scan vulnerable application

```bash
bandit vulnerable_app.py

Scan secure application
bandit secure_app.py

The vulnerable file showed security issues, while the secure file showed:

No issues identified.
Project Structure
CodeAlpha_Secure_Coding_Review/
│
├── vulnerable_app.py
├── secure_app.py
├── security_review_report.md
├── README.md
└── screenshots/
    ├── 1_bandit_vulnerable_scan_findings.png
    ├── 2_bandit_vulnerable_scan_summary.png
    └── 3_bandit_secure_scan_result.png

Screenshots
    Bandit Vulnerable Scan Findings
    Bandit Vulnerable Scan Summary
    Bandit Secure Scan Result

Security Review Report
    The full security review report is available here:


Learning Outcome

    Through this task, I learned how to identify common secure coding issues such as SQL injection, hardcoded credentials, and insecure password handling.
    I also learned how static analysis tools like Bandit can help developers detect security issues in Python applications.

Ethical Note

    This project is created only for educational purposes.
    The vulnerable application is intentionally created to demonstrate secure coding issues and should not be used in real-world systems.