from django.db import models
from django.core.exceptions import ValidationError
from Coaching_Centers.models import CoachingCenters
from academics.models import Course,ProgramCategory
from accounts.models import User


class Batch(models.Model):
    BATCH_TYPE_CHOICES = [
        ("regular", "Regular"),
        ("crash_course", "Crash Course"),
        ("weekend", "Weekend"),
    ]

    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("ongoing", "Ongoing"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    coaching_center = models.ForeignKey(
        CoachingCenters,
        on_delete=models.CASCADE,
        related_name="batches"
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="batches"
    )
    batch_name = models.CharField(max_length=100)
    batch_code = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    current_schedule = models.TextField(null=True, blank=True)
    batch_type = models.CharField(max_length=20, choices=BATCH_TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="upcoming")
    max_students = models.PositiveIntegerField()
    current_students = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("coaching_center", "batch_code")

    def clean(self):
        if self.course.coaching_center_id != self.coaching_center_id:
            raise ValidationError(
                "Course and batch must belong to the same coaching center."
            )
        if self.current_students > self.max_students:
            raise ValidationError("Batch capacity exceeded.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.batch_name} - {self.batch_code}"



class Enrollment(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
        ("dropped", "Dropped"),
    ]

    coaching_center = models.ForeignKey(
        CoachingCenters,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    program_category = models.ForeignKey(    
        ProgramCategory,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    batch = models.ForeignKey(
        Batch,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    enrollment_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        # 1️⃣ Program → Course
        if self.course.program_category_id != self.program_category_id:
            raise ValidationError(
                "Course does not belong to selected program category."
            )

        # 2️⃣ Batch → Course
        if self.batch.course_id != self.course_id:
            raise ValidationError(
                "Batch does not belong to selected course."
            )

        # 3️⃣ Coaching center consistency
        if self.batch.coaching_center_id != self.coaching_center_id:
            raise ValidationError(
                "Enrollment center mismatch."
            )

        # 4️⃣ Capacity
        if self.batch.current_students >= self.batch.max_students:
            raise ValidationError(
                "Batch is already full."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.email} enrolled in {self.batch.batch_name}"