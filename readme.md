
### ABOUT PROJECT ###
This project was made to demonstrate some of the most common web page vulnerabilities. The flaws and their fixes are all in the code. All the fixes to the flaws have been commented out with python's multiline comment. To patch the vulnerability just remove the multiline comments.

### REQUIREMENTS ###
1. Python 3.10+
2. Pip
3. Django

### INSTALLATION ###
1. git clone https://github.com/santeriq/mooc-cybersecurity-project.git
2. Navigate to /mooc-cybersecurity-project/csb_project
3. python -m venv venv
4. source venv/bin/activate
5. pip install -r requirements.txt


### START THE APP ###
1. python manage.py makemigrations
2. python manage.py migrate
3. python manage.py runserver
4. the app will most likely open on http://127.0.0.1:8000/


### FLAW REPORT ###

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