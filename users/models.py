from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User model extending AbstractUser.
    Enforces unique emails and keeps registration/profile extensible.
    """
    email = models.EmailField(unique=True, verbose_name="email address")

    # Use email or username for authentication. By default we keep username,
    # but email is unique.
    
    def __str__(self):
        return self.username
