We recommend that you use the 2021 list and use the following flaws:
(1) Broken Access Control
(2) Cryptographic Failures
(3) Injection
(4) Identification and Authentication Failures
(5) Security Logging and Monitoring Failures.



Chat app:
1. login_page
2. logged_in_page



LINK: link to the repository
installation instructions if needed

FLAW 1:
exact source link pinpointing flaw 1...
description of flaw 1...
how to fix it...

FLAW 2:
(2) Cryptographic Failures
File: 
exact source link pinpointing flaw 2...
description of flaw 2...
how to fix it...

...

FLAW 4:
(4) Identification and Authentication Failures
File: views.py
Function: register()
Reason: The function only checks whether the username already exists. There are no checks for the password length or how "brutable" it is. Will allow anything as a password currently, making bruting password fast.
Fix: Add password validation. For example, password must be at least 10 characters long, contain at least one uppercase character, one special character, and one number. This will make the password harder to guess and slower to brute-force.

FLAW 5:
exact source link pinpointing flaw 5...
description of flaw 5...
how to fix it...