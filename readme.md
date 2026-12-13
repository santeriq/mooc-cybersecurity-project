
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

---

FLAW 1: Broken Access Control

Where: Line 169. in [views.py](https://github.com/santeriq/mooc-cybersecurity-project/blob/ecdf98a0d1852186e786cb2c438f4475f6232013/csb_project/vulnerable_app/views.py#L169)

Description: The request is not checked for a valid sessionid before letting the user access chat.

Fix: Added userid and a check for it.

---

FLAW 2: Cryptographic Failures

Where: Line 119. in [views.py](https://github.com/santeriq/mooc-cybersecurity-project/blob/ecdf98a0d1852186e786cb2c438f4475f6232013/csb_project/vulnerable_app/views.py#L119)

Description: The password is currently being stored as plain text.

Fix: Hash the password before storing it and then store the hash. To validate password you use django's check_password() function to check if the input password's hash matches the hash stored in the database.

---

FLAW 3: SQL Injection

Where: Line 180. in [views.py](https://github.com/santeriq/mooc-cybersecurity-project/blob/ecdf98a0d1852186e786cb2c438f4475f6232013/csb_project/vulnerable_app/views.py#L180)

Description: User input is being directly stitched to the SQL query. This allows the user to form a malicious query multiple ways. The vulnerability in this example is very made up because allowing multiline SQL script makes no logical sense here. It was used to implement it easier and giving the user more possibilities for malicious message contents. SQL injection is very possible even with a single line query.

Fix: Most frameworks offer a safe way to add user input to the queries such as Django's models.

---

FLAW 4: Identification and Authentication Failures

Where: Line 109. in [views.py](https://github.com/santeriq/mooc-cybersecurity-project/blob/ecdf98a0d1852186e786cb2c438f4475f6232013/csb_project/vulnerable_app/views.py#L109)

Description: The function only checks whether the username already exists. There are no checks for the password length or how "brutable" it is. Will allow anything as a password currently, making bruting password fast.

Fix: Add password validation. For example, password must be at least 10 characters long, contain at least one uppercase character, one special character, and one number. This will make the password harder to guess and slower to brute-force.
In this case the password check will be at least 10 characters long. Enable this check by removing the multiline comment from register() function.

---

FLAW 5: Security Logging and Monitoring Failures.

Where: Line 42. in [views.py](https://github.com/santeriq/mooc-cybersecurity-project/blob/ecdf98a0d1852186e786cb2c438f4475f6232013/csb_project/vulnerable_app/views.py#L42)

Description: No security logging and monitoring wrong password attempts. Currently the user has no limit to how many password attempts he or she can make. This allows the password to be easily bruteforced.

Fix: An easy fix to this can be limiting the amount of tries user gets before a cooldown. In this project the fix is by implementing a 24 hour cooldown mechanism after 10 wrong attempts. However, this is not a great way to solve the issue. The same computer can continue bruteforcing the other accounts still. Some sort of a "shadow ban" should be implemented where the IP address is marked and all the requests from it will be immediately dropped for 24 hours.