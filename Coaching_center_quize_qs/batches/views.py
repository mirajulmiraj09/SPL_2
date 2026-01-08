from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Batch,Enrollment,Course
from .serializers import BatchSerializer, BatchCreateSerializer, EnrollmentSerializer, EnrollmentCreateSerializer, EnrollmentStatusSerializer
from rest_framework.response import Response
from rest_framework.decorators import action

class BatchViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "create":
            return BatchCreateSerializer
        return BatchSerializer

    def get_queryset(self):
        user = self.request.user

        if not hasattr(user, "coaching_center"):
            return Batch.objects.none()

        queryset = Batch.objects.filter(
            coaching_center=user.coaching_center
        )

        # 🔥 Nested route: /courses/{course_id}/batches/
        course_id = self.kwargs.get("course_id")
        if course_id:
            queryset = queryset.filter(course_id=course_id)

        return queryset
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        if not queryset.exists():
            return Response(
                {"message": "No batches found for this course."}
            )

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class EnrollmentViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "create":
            return EnrollmentCreateSerializer
        if self.action == "update_status":
            return EnrollmentStatusSerializer
        return EnrollmentSerializer

    def get_queryset(self):
        user = self.request.user

        if user.role == "student":
            enrollment = user.enrollments.first()
            if not enrollment:
                return Batch.objects.none()

            coaching_center = enrollment.coaching_center

        else:
            coaching_center = user.coaching_center

        queryset = Batch.objects.filter(coaching_center=coaching_center)

        program_id = self.request.query_params.get("program")
        if program_id:
            queryset = queryset.filter(course__program_category_id=program_id)

        return queryset
    @action(
        detail=True,
        methods=["put"],
        url_path="status"
    )
    def update_status(self, request, pk=None):
        enrollment = self.get_object()
        serializer = self.get_serializer(
            enrollment, data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Enrollment status updated"})