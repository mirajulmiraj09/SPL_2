from django.db import models
from Coaching_Centers.models import CoachingCenters
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin
from accounts.managers import CustomUserManager

class User(AbstractBaseUser,PermissionsMixin):
    ROLE_CHOICES  = [
        ("super_admin", "Super Admin"),
        ("super_admin_staff","Super Admin Staff"),
        ("coaching_admin","Coaching Admin"),
        ("manager","Manager"),
        ("teacher","Teacher"),
        ("student","Student"),
    ]

    ACCESS_CHOICES = [
        ("free","Free"),
        ("paid","Paid"),    
    ]
    coaching_center = models.ForeignKey(
        CoachingCenters,
        on_delete=models.SET_NULL,
        null = True,
        blank= True,
    )
    first_name = models.CharField(max_length=55,null=True,blank=True)
    last_name = models.CharField(max_length=55,null=True,blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15,unique=True)

    role = models.CharField(max_length=30,choices=ROLE_CHOICES)
    access_type = models.CharField(max_length=10,choices=ACCESS_CHOICES,null=True,blank=True)

    activated_by = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="activated_users"
    )
    activated_at = models.DateTimeField(null=True, blank=True)

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["phone"]

    objects = CustomUserManager()

    def __str__(self):
        return self.email

class UserProfile(models.Model):
    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
        ("others", "Others"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=True,
        null=True
    )
    address = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.email


class Student(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student"
    )
    class_name = models.CharField(max_length=55)
    group_name = models.CharField(max_length=55)
    guardian_name = models.CharField(max_length=55)
    guardian_phone = models.CharField(max_length=15)

    def __str__(self):
        return self.user.email
    


class Teacher(models.Model):
    STATUS_CHOICES = [
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="teacher"
    )
    subject_specialization = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date = models.DateTimeField(auto_now=True)
    experience = models.PositiveIntegerField(help_text="Experience in years")
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="full_time"
    )

    def __str__(self):
        return f"{self.user.email} - {self.subject_specialization}"


class Staff(models.Model):
    DESIGNATION_CHOICES = [
        ("super_admin_staff", "Super Admin Staff"),
        ("coaching_admin", "Coaching Admin"),
        ("manager", "Manager"),
    ]

    BELONGS_TO_CHOICES = [
        ("platform", "Platform"),
        ("center", "Center"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="staff"
    )
    designation = models.CharField(
        max_length=20,
        choices=DESIGNATION_CHOICES
    )
    belongs_to = models.CharField(
        max_length=10,
        choices=BELONGS_TO_CHOICES
    )
    special_permissions = models.TextField(
        blank=True,
        null=True,
        help_text="Comma separated or JSON permissions"
    )
    joining_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - {self.designation}"
