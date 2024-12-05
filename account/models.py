from django.db import models
from django.contrib.auth.models import AbstractUser

#Create your models here.

class MyUser(AbstractUser):
    # is_admin = models.BooleanField(default=False, verbose_name='مدیر سایت')

    class Meta():
        verbose_name = 'کاربران'
        verbose_name_plural = 'کاربران'
