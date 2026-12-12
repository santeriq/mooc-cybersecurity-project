from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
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

        print("Username: ", username)
        print("Password: ", password)

        # Check if the user exists and if passwords match.
        try:
            user = User.objects.get(username=username)
            if password == user.password:
                return redirect("/main/")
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


        # Lets implement this the dumb way.
        valid_username = True
        valid_password = True


        # Check if the username already exists
        if User.objects.filter(username=username).exists():
            valid_username = False

        
        # Check if the password is at least 10 characters long
        '''
        if not password_validation(password):
            valid_password = False
        '''

        if (valid_username and valid_password):
            User.objects.create(
                username=username,
                password=password,
            )

            print("User created:", username)
            print("Password:", password)

            return redirect("/main")
        
        else:
            print("Failed to create user")


    return render(request, 'register.html')



# <================= THIS LATER ========================>
# @login_required
def main(request):
    return render(request, "main.html")