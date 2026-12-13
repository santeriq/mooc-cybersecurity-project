from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password

# Lets implement this the dumb way to leave SQL injection vulnerability.
from django.db import connection

from time import time

from .models import User, Messages
from .helpers import password_validation, day_has_passed

# Create your views here.


def home(request):
    return redirect('login')


def login(request):
    if request.method == "POST":
        username = request.POST.get("username").lower()
        password = request.POST.get("password")
        password_correct = False
        password_guess_allowed = True

        print("Username: ", username)
        print("Password: ", password)




        # Check if the user exists and if passwords match.
        try:
            user = User.objects.get(username=username)
            login_attempts_left = (user.failed_login_attempts < 10)
            day_passed = day_has_passed(user.last_failed_login_time)

            print(login_attempts_left)
            print(day_passed)

            '''
            # FLAW 5:
            # (5) Security Logging and Monitoring Failures.
            if (not login_attempts_left and not day_passed):
                password_guess_allowed = False
            # FLAW 5.
            '''
            
            

            if password_guess_allowed:
                # Check if the password is hashed.
                # This is here just to make the vulnerability togglable.
                if user.password_hashed:
                    password_correct = check_password(password, user.password)
                else:
                    password_correct = (password == user.password)

                if password_correct:
                    user.failed_login_attempts = 0
                    user.last_failed_login_time = 0
                    user.save()
                    request.session["user_id"] = user.id
                    request.session["username"] = username
                    return redirect("/chat")
                else:
                    print("Wrong password")

                    user.failed_login_attempts += 1
                    user.last_failed_login_time = int(time())
                    user.save()

                    print("Attempts:", user.failed_login_attempts)
                    print("Last failed login:", user.last_failed_login_time)

                    return render(request, "login.html")

            else:
                print("No password guesses left")
                return redirect("/suspicious_activity")

        except Exception as error:
            print("Error logging in:", error)


    return render(request, 'login.html')


def register(request):
    if request.method == "POST":
        username = request.POST.get("username").lower()
        password = request.POST.get("password")


        # Lets implement this the dumb way to make fixes togglable easily.
        valid_username = True
        valid_password = True
        password_hashing = False



        # Check if the username already exists
        if User.objects.filter(username=username).exists():
            valid_username = False

        
        # Check if the password is at least 10 characters long
        '''
        # FLAW 4:
        # (4) Identification and Authentication Failures
        if not password_validation(password):
            valid_password = False
        # FLAW 4.
        '''


        # Implementing the password hashing.
        '''
        # FLAW 2:
        # (2) Cryptographic Failures
        password_hashing = True
        # FLAW 2.
        '''


        if (valid_password and password_hashing):
            final_password = make_password(password)

        if (valid_password and not password_hashing):
            final_password = password

        

        if (valid_username and valid_password):
            User.objects.create(
                username=username,
                password=final_password,
                password_hashed=password_hashing,
            )

            print("User created:", username)
            print("Password:", final_password)
            request.session["username"] = username

            return redirect("/chat")
        
        else:
            print("Username:", username)
            print("Password:", password)
            print("Failed to create user")


    return render(request, 'register.html')



def suspicious_activity(request):
    return render(request, "suspicious_activity.html")


def logout(request):
    request.session.flush()
    return redirect("login")


def chat(request):

    '''
    # FLAW 1:
    # (1) Broken Access Control
    if "user_id" not in request.session:
        return redirect("login")
    # FLAW 1.
    '''
    

    sql_injection_allowed = True

    '''
    # FLAW 3:
    # (3) Injection
    sql_injection_allowed = False
    # FLAW 3.
    '''

    username = request.session.get("username")
     
    if request.method == "GET":
        data = {
            "username": username,
            "messages": Messages.objects.all()
        }

        return render(request, "chat.html", data)


    if request.method == "POST":
        message = request.POST.get("message")
        print("Message:", message)

        if sql_injection_allowed:
            sql = f"""INSERT INTO vulnerable_app_messages (message_from_username, message) VALUES ('{username}', '{message}');"""
            print("SQL injection enabled")
            print("SQL query:", sql)
            connection.ensure_connection()
            db_connection = connection.connection
            db_connection.executescript(sql)

        else:
            print("SQL injection disabled")
            Messages.objects.create(
                message_from_username=username,
                message=message
                )

        return redirect("/chat")
