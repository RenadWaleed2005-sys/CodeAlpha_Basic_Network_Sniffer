# Task 3: Secure Coding Review Report

This repository contains a code review for a vulnerable Python script (`secure_review.py`) and provides the security analysis and remediation for the identified vulnerabilities.


## Identified Vulnerabilities

### 1. Hardcoded Credentials
* **Risk:** Critical
* **Description:** The database password is hardcoded directly into the source code (`DB_PASSWORD = "..."`). Anyone with access to the repository can steal the credentials.
* **Remediation:** Store sensitive credentials in environment variables or a secure configuration file, never in the source code.

### 2. Command Injection
* **Risk:** High
* **Description:** The script uses `os.system()` with direct unsanitized user input (`filename`). An attacker can exploit this by entering a command like `; rm -rf /` to execute arbitrary commands on the system.
* **Remediation:** Avoid using shell execution functions, or strictly sanitize inputs and use safe libraries like `subprocess` with shell=False.

### 3. SQL Injection (SQLi)
* **Risk:** High
* **Description:** User input is concatenated directly into the SQL query string (`username`). Attackers can bypass authentication by entering values like `' OR '1'='1`.
* **Remediation:** Use parameterized queries (prepared statements) to isolate user input from the SQL command logic.
