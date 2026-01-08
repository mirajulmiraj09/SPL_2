from django.contrib.auth.models import BaseUserManager
import re
from django.core.exceptions import ValidationError


def validate_strong_password(password):
    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters")

    if not re.search(r"[A-Z]", password):
        raise ValidationError("Password must contain at least one uppercase letter")

    if not re.search(r"[a-z]", password):
        raise ValidationError("Password must contain at least one lowercase letter")

    if not re.search(r"\d", password):
        raise ValidationError("Password must contain at least one digit")

    if not re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>,.?/]", password):
        raise ValidationError("Password must contain at least one special character")
    


class CustomUserManager(BaseUserManager):
    def create_user(self,email,phone,role,password=None,**extra_fields):
        if not email:
            raise ValueError("Email is required")
        
        email = self.normalize_email(email)

        if role in ["super_admin"]:
            is_active = True

        user = self.model(
            email = email,
            phone = phone,
            role = role,
            **extra_fields     
        )

        if password:
            validate_strong_password(password)
            user.set_password(password)
        else:
            user.set_unusable_password()

        user.save(using=self._db)
        return user
    
    def create_superuser(self,email,phone,password=None,**extra_fields):
        if not password:
            raise ValueError("Superuser must have a password")
        
        user = self.create_user(
            email = email,
            phone = phone,
            role="super_admin",
            password=password,
            **extra_fields  
        )
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user 