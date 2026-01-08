from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import TeachingAssignment
from .serializers import TeachingAssignmentSerializer
from .permissions import IsOwnerOrCoachingAdminManager

class TeachingAssignmentViewSet(ModelViewSet):
    serializer_class = TeachingAssignmentSerializer
    permission_classes = [
        IsAuthenticated,
        IsOwnerOrCoachingAdminManager
    ]

    def get_queryset(self):
        user = self.request.user

        # Coaching Admin / Manager → see all in their center
        if user.role in ["coaching_admin", "coaching_manager"]:
            return TeachingAssignment.objects.filter(
                batch__course__coaching_center=user.coaching_center
            )

        # Teacher → only his own assignments
        if user.role == "teacher":
            return TeachingAssignment.objects.filter(
                teacher__user=user
            )

        # Others → no access
        return TeachingAssignment.objects.none()
