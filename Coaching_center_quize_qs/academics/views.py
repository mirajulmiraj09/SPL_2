from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from academics.models import ProgramCategory,Course,Subject
from academics.serializers import ProgramCategorySerializer, CourseSerializer,SubjectSerializer,SubjectCreateSerializer
from rest_framework.exceptions import PermissionDenied
from academics.permissions import IsCoachingAdmin
from rest_framework.response import Response

class ProgramCategoryViewSet(ModelViewSet):
    serializer_class = ProgramCategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        # super_admin has NO access
        if user.role != "coaching_admin":
            return ProgramCategory.objects.none()
        # coaching_admin → only own coaching center
        if hasattr(user, "coaching_center"):
            return ProgramCategory.objects.filter(
                coaching_center=user.coaching_center
            )

        return ProgramCategory.objects.none()

    def perform_create(self, serializer):
        user = self.request.user

        # 🔒 ONLY coaching_admin
        if user.role != "coaching_admin":
            raise PermissionDenied(
                "Only coaching admins can create program categories."
            )

        # 🔒 Must own a coaching center
        if not hasattr(user, "coaching_center"):
            raise ValidationError(
                "You do not have a coaching center."
            )

        serializer.save(coaching_center=user.coaching_center)



class CourseViewSet(ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = [IsCoachingAdmin]

    def get_queryset(self):
        user = self.request.user
        return Course.objects.filter(
            coaching_center=user.coaching_center
        )

    def perform_create(self, serializer):
        user = self.request.user

        if not user.coaching_center:
            raise PermissionDenied("Coaching center not assigned.")

        serializer.save(coaching_center=user.coaching_center)



class SubjectViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == "create":
            return SubjectCreateSerializer
        return SubjectSerializer

    def get_queryset(self):
        user = self.request.user

        if not hasattr(user, "coaching_center"):
            return Subject.objects.none()

        queryset = Subject.objects.filter(
            course__coaching_center=user.coaching_center
        )

        course_id = self.kwargs.get("course_id")
        if course_id:
            queryset = queryset.filter(course_id=course_id)

        return queryset