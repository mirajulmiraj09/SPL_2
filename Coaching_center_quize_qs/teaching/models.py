from django.db import models
from accounts.models import Teacher
from academics.models import Subject, Course
from batches.models import Batch

class TeachingAssignment(models.Model):
    ROLE_CHOICES = [
        ('lead','Lead'),
        ('assistant','Assistant'),
        ('guest','Guest'),    
    ]

    CLASS_TYPE_CHOICES = [
        ('theory','Theory'),
        ('problem_solving', 'Problem Solving'),
        ('revision', 'Revision'),
        ('model_test', 'Model Test'),
        ('practical','Practical'),
        ('both','Both'),    
    ]
    DAY_CHOICES = [
        ('Sunday','Sunday'),
        ('Monday','Monday'),
        ('Tuesday','Tuesday'),
        ('Wednesday','Wednesday'),
        ('Thursday','Thursday'),
        ('Friday','Friday'),
        ('Saturday','Saturday'),
    ]
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    class_type = models.CharField(max_length=30, choices=CLASS_TYPE_CHOICES)
    class_day = models.CharField(max_length=10, choices=DAY_CHOICES)

    start_time = models.TimeField()
    end_time = models.TimeField()

    assigned_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('teacher', 'subject', 'batch', 'class_day')