from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password

from .models import User
from .helpers import password_validation

# Create your views here.


def home(request):
    return redirect('login')


@csrf_exempt
def login(request):
    if request.method == "POST":
        username = request.POST.get("username").lower()
        password = request.POST.get("password")
        password_correct = False

        print("Username: ", username)
        print("Password: ", password)


        # Check if the user exists and if passwords match.
        try:
            user = User.objects.get(username=username)

            # Check if the password is hashed.
            # This is here just to make the vulnerability togglable.
            if user.password_hashed:
                password_correct = check_password(password, user.password)
            else:
                password_correct = (password == user.password)

            if password_correct:
                return redirect("/chat/")
            else:
                print("Wrong password")
                return render(request, "login.html")

        except:
            print("Username not found")


    return render(request, 'login.html')



@csrf_exempt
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
        '''


        # Implementing the password hashing.
        '''
        # FLAW 2:
        # (2) Cryptographic Failures
        password_hashing = True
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

            return redirect("/chat")
        
        else:
            print("Failed to create user")


    return render(request, 'register.html')



# <================= THIS LATER ========================>
# @login_required
def chat(request):
    return render(request, "chat.html")