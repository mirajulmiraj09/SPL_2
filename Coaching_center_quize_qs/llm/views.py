from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from django.shortcuts import get_object_or_404
from django.db import transaction

from .serializers import GenerateQuestionSerializer
from .models import QuestionBank
from .utils import generate_mcq, generate_descriptive
from .permissions import IsCoachingAdminOrManager

from academics.models import Subject, Course


class GenerateQuestionCreateAPIView(CreateAPIView):
    serializer_class = GenerateQuestionSerializer
    permission_classes = [IsCoachingAdminOrManager]

    def perform_create(self, serializer):
        data = serializer.validated_data

        subject = get_object_or_404(Subject, id=data['subject_id'])
        course = get_object_or_404(Course, id=data['course_id'])

        qtype = data.get('question_type')
        if qtype not in ('mcq', 'descriptive'):
            raise ValidationError({'question_type': 'Invalid question_type'})

        # generate and persist inside a transaction to avoid partial writes
        with transaction.atomic():
            if qtype == 'mcq':
                generated_text = generate_mcq(data['context'], data['difficulty'])
            else:
                generated_text = generate_descriptive(data['context'], data['difficulty'])

            self.question = QuestionBank.objects.create(
                subject=subject,
                course=course,
                question_text=generated_text,
                question_type=qtype,
                difficulty=data['difficulty'],
                created_by=getattr(self.request, 'user', None),
                source='llm'
            )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        # perform_create will set self.question
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        if hasattr(self, 'question') and self.question is not None:
            return Response(
                {
                    "message": "Question generated successfully",
                    "question_id": self.question.id,
                    "question": self.question.question_text
                },
                status=status.HTTP_201_CREATED,
                headers=headers
            )

        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
