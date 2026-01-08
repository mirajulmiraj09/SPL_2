from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from accounts.serializers.staff import StaffCreateSerializer


class StaffCreateView(CreateAPIView):
    serializer_class = StaffCreateSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        user = request.user

        # 🔐 Permission check
        if user.role not in ["super_admin", "coaching_admin"]:
            return Response(
                {"detail": "You do not have permission to create staff."},
                status=status.HTTP_403_FORBIDDEN
            )

        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        """
        Actual object creation
        """
        staff = serializer.save()

        # You can add logging / email here later
        return staff

    def get_success_headers(self, data):
        return {}
