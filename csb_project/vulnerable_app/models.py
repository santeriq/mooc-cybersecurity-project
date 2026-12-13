from django.db import models

# Create your models here.


class User(models.Model):
    username = models.CharField(unique=True)
    password = models.CharField()
    password_hashed = models.BooleanField(default=False)
    failed_login_attempts = models.IntegerField(default=0)
    last_failed_login_time = models.BigIntegerField(default=0)

    def __str__(self):
        return self.username


class Messages(models.Model):
    message = models.CharField()
    message_by_user_id = models.IntegerField()
