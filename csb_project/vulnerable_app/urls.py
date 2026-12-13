from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login', views.login, name='login'),
    path('register', views.register, name='register'),
    path('chat/', views.chat, name='chat'),
    path('suspicious_activity', views.suspicious_activity, name='suspicious_activity'),
    path('logout', views.logout, name='logout'),
]