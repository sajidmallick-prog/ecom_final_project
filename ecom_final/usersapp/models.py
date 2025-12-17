from django.contrib.auth.models import AbstractUser
from django.db import models

from django.contrib.auth.base_user import BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be set")
        email = self.normalize_email(email)

        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

class User(AbstractUser):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=False, blank=True, null=True)  # Allow blank usernames
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True, blank=True, null=True)
    dob = models.DateField(null=True, blank=True)
    user_type = models.CharField(
        max_length=10, choices=[('customer', 'Customer'), ('admin', 'Admin')],
        default='customer'  # Default to 'customer'
    )

    USERNAME_FIELD = 'email'  # Login with email instead of username
    REQUIRED_FIELDS = ['first_name', 'last_name']  # <-- ADD username here

      # Assign your custom manager here:
    objects = CustomUserManager()

    def save(self, *args, **kwargs):
        #Auto-generate a username if it's blank
        if not self.username:
            self.username = f"user_{self.email.split('@')[0]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email  # Using email as the primary identifier
