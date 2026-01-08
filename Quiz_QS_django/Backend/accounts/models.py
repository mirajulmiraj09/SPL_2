from django.db import models
from django.contrib.auth.models import AbstractUser
from django_countries.fields import CountryField
from accounts.managers import CustomUserManager
# Create your models here.


class User(AbstractUser):
    username = None
    ROLE_CHOICES = (
        ('Teacher','Teacher'),
        ('Student','Student'),
        ('Admin','Admin'),
    )

    email = models.EmailField(unique=True)
    USERNAME_FIELD='email'
    REQUIRED_FIELDS = []
    objects = CustomUserManager()

    role = models.CharField(max_length=10,choices=ROLE_CHOICES,default='Student')
    phone_number = models.CharField(max_length=15,blank=True,null=True)
    address = models.CharField(max_length=250,blank=True,null=True)
    date_of_birth = models.DateField(blank=True,null=True)
    
    
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('others', 'Others'),
        ('not_specified', 'Not Specified'),
    )
    gender = models.CharField(max_length=20,choices=GENDER_CHOICES,default='not_specified',blank=True,null=True)
    nationality = CountryField(blank=True,null=True)

    def __str__(self):
        return self.email


class TeacherProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='teacher_profile')
    department = models.CharField(max_length=60, blank=True, null=True)
    designation = models.CharField(max_length=150, blank=True, null=True)
    course_instructor = models.CharField(max_length=250, blank=True, null=True)
    image = models.ImageField(upload_to='assets/Teachers/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.email}'s Profile"
    

class StudentProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='student_profile')
    roll_no = models.CharField(max_length=25,blank=True,null=True)
    session = models.CharField(max_length=60,blank=True,null=True)
    program = models.CharField(max_length=60,blank=True,null=True)
    semester = models.CharField(max_length=60,blank=True,null=True)
    image =  models.ImageField(upload_to='assets/Students/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.email}'s Profile"