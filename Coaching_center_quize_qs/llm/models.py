from django.db import models
from django.conf import settings

class QuestionBank(models.Model):

    QUESTION_TYPE = (
        ('mcq', 'MCQ'),
        ('descriptive', 'Descriptive'),
    )

    DIFFICULTY = (
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    )

    SOURCE = (
        ('manual', 'Manual'),
        ('llm', 'LLM'),
    )

    subject = models.ForeignKey(
        'academics.Subject',
        on_delete=models.CASCADE,
        related_name='questions'
    )

    course = models.ForeignKey(
        'academics.Course',
        on_delete=models.CASCADE,
        related_name='questions'
    )

    question_text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPE)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY)

    expected_answer = models.TextField(null=True, blank=True)
    max_marks = models.IntegerField(default=1)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    source = models.CharField(max_length=20, choices=SOURCE, default='llm')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question_text[:50]
