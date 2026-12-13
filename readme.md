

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


### EXAMPLE ###
FLAW 1:
exact source link pinpointing flaw 1...
description of flaw 1...
how to fix it...


### Actual flaws ###

FLAW 1:
(1) Broken Access Control
Where: views.py, chat()
Description: The request is not checked for a valid sessionid before letting the user access chat.
Fix: Added userid and a check for it.


FLAW 2:
(2) Cryptographic Failures
Where: views.py, register()
Description: The password is currently being stored as plain text.
Fix: Hash the password before storing it and then store the hash. To validate password you use django's check_password() function to check if the input password's hash matches the hash stored in the database.

FLAW3:
(3) Injection
Where:
Description:
Fix:

FLAW 4:
(4) Identification and Authentication Failures
Where: views.py, register()
Description: The function only checks whether the username already exists. There are no checks for the password length or how "brutable" it is. Will allow anything as a password currently, making bruting password fast.
Fix: Add password validation. For example, password must be at least 10 characters long, contain at least one uppercase character, one special character, and one number. This will make the password harder to guess and slower to brute-force.
In this case the password check will be at least 10 characters long. Enable this check by removing the multiline comment from register() function.


FLAW 5:
(5) Security Logging and Monitoring Failures.
Where: views.py, login()
Description: No security logging and monitoring wrong password attempts. Currently the user has no limit to how many password attempts he can make. This allows the password to easily be bruteforced.
Fix: Add a limit of 10 password attempts per day.