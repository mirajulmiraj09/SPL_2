from rest_framework.generics import CreateAPIView,GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.db import models
from django.contrib.auth import get_user_model
from accounts.serializers.coaching_admin import CoachingAdminApplySerializer,CoachingAdminApproveSerializer
from accounts.utils.email import send_coaching_admin_apply_email
from Coaching_Centers.models import CoachingCenters
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from accounts.utils.email import send_set_password_email
from django.utils import timezone


User = get_user_model()

class CoachingAdminApplyView(CreateAPIView):
    serializer_class = CoachingAdminApplySerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        coaching_center = serializer.save()

        # 🔹 Superuser + Staff email list
        recipients = User.objects.filter(
            is_active=True
        ).filter(
            models.Q(is_superuser=True) | models.Q(is_staff=True)
        ).values_list("email", flat=True)

        # 🔹 Send email
        if recipients:
            send_coaching_admin_apply_email(list(recipients), coaching_center)

        return Response(
            {
                "message": "Application submitted successfully. Wait for admin approval.",
                "coaching_center_id": coaching_center.id
            },
            status=status.HTTP_201_CREATED
        )

class CoachingAdminApproveView(GenericAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = CoachingAdminApproveSerializer

    def post(self, request, center_id):

        if not (request.user.is_superuser or request.user.is_staff):
            return Response(
                {"detail": "Permission denied"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        coaching_center = get_object_or_404(
            CoachingCenters,
            id=center_id,
            status="pending"
        )

        admin_user = User.objects.filter(
            coaching_center=coaching_center,
            role="coaching_admin"
        ).first()

        if not admin_user:
            return Response(
                {"detail": "Coaching admin not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # ✅ SAVE WHO APPROVED (NOT ACTIVE YET)
        admin_user.activated_by = request.user
        admin_user.save(update_fields=["activated_by"])

        # ✅ UPDATE CENTER STATUS
        coaching_center.status = "approved"
        coaching_center.save(update_fields=["status"])

        # 📧 SEND SET PASSWORD EMAIL
        send_set_password_email(admin_user)

        return Response(
            {
                "message": "Application approved. Password setup email sent.",
                "approved_by": request.user.email,
                "coaching_admin": admin_user.email,
            },
            status=status.HTTP_200_OK
        )
