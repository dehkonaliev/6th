from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    photo = models.ImageField(upload_to='users/', blank=True, null=True)
    
    def __str__(self):
        return self.username
