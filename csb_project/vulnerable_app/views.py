from django.shortcuts import render, redirect

# Create your views here.


def home(request):
    return redirect('login')

def login(request):
    return render(request, 'login.html')

def create(request):
    return render(request, 'register.html')
