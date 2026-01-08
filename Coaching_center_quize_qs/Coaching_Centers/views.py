from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import CoachingCenters
from .serializers import CoachingCenterSerializer

class CoachingCenterViewSet(ModelViewSet):
    queryset = CoachingCenters.objects.all()
    serializer_class = CoachingCenterSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        # ❌ No one can create coaching center directly
        raise PermissionDenied(
            "You cannot create a coaching center directly. Please apply for coaching admin."
        )