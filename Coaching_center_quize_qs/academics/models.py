from django.db import models
from django.core.exceptions import ValidationError
from Coaching_Centers.models import CoachingCenters


class ProgramCategory(models.Model):
    coaching_center = models.ForeignKey(
        CoachingCenters,
        on_delete=models.CASCADE,
        related_name="program_categories"
    )
    category_name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name


class Course(models.Model):
    coaching_center = models.ForeignKey(
        CoachingCenters,
        on_delete=models.CASCADE,
        related_name="center_courses"
    )
    program_category = models.ForeignKey(
        ProgramCategory,
        on_delete=models.CASCADE,
        related_name="program_category_courses"
    )
    course_title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    duration = models.CharField(max_length=50)
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.program_category.coaching_center.id != self.coaching_center.id:
            raise ValidationError(
                "Program category and course must belong to the same coaching center."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.course_title


class Subject(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="subjects"
    )
    subject_name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    subject_code = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("course", "subject_code")

    def __str__(self):
        return self.subject_name
