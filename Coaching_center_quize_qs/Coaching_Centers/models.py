from django.db import models

# Create your models here.
class CoachingCenters(models.Model):
    CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("active", "Active"), 
        ("inactive", "Inactive")
    ]
    center_name = models.CharField(max_length=255)
    location = models.TextField()
    contact_number = models.CharField(max_length=255)
    email = models.EmailField()
    status = models.CharField(max_length=10,choices=CHOICES,default="pending")

    def __str__(self):
        return self.center_name