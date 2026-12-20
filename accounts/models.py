from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Add any additional fields you want for your custom user model
    ROLE_CHOICES = [
        ('empolyer', 'Employer'),
        ('seeker', 'job Seeker'),
    ]
    role = models.CharField(max_length = 20, choices=ROLE_CHOICES, default='seeker')

    def __self__(self):
        return self.username