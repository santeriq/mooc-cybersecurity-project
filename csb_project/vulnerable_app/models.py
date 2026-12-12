from django.db import models

# Create your models here.


class User(models.Model):
    username = models.CharField(unique=True)
    password = models.CharField()
    password_hashed = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class Chats(models.Model):
    chat_name = models.CharField()
