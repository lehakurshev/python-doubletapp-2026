from django.contrib.auth.models import AbstractUser
from django.db import models


class AdminUser(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    telegram_user_id = models.BigIntegerField(unique=True)
