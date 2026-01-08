from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from accounts.serializers.auth import LoginSerializer, SetPasswordSerializer,LogoutSerializer
from accounts.services.jwt_service import generate_jwt_tokens
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from rest_framework import status
from accounts.models import User
from rest_framework.generics import GenericAPIView,CreateAPIView
from accounts.serializers.auth import MeSerializer
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import logout as django_logout
from accounts.services.tokens import verify_uid_token
from accounts.serializers.auth import SetPasswordSerializer
from django.shortcuts import get_object_or_404
from django.utils.encoding import force_str



class ActivationAccountView(APIView):
    permission_classes = []

    def get(self,request,uid,token):
        try:
            user_id = urlsafe_base64_decode(uid).decode()
            user = User.objects.get(pk=user_id)
        except Exception:
            return Response({"error":"Invalid Link"},status=400)
        
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save(update_fields=["is_active"])
            return Response({"message": "Account activated successfully"})
        
        return Response({"error": "Activation link expired"}, status=400)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        return Response(generate_jwt_tokens(user))

class LogoutView(CreateAPIView):
    serializer_class = LogoutSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        # 🔴 Django session logout
        django_logout(request)

        return Response(
            {"message": "Logged out successfully"},
            status=status.HTTP_200_OK
        )


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = MeSerializer(request.user)
        return Response(serializer.data)



class SetPasswordView(APIView):
    permission_classes = [AllowAny]

    # 🔹 Email link click
    def get(self, request):
        uid = request.query_params.get("uid")
        token = request.query_params.get("token")

        if not uid or not token:
            return Response(
                {"detail": "Invalid link"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "message": "Valid link",
                "uid": uid,
                "token": token
            },
            status=status.HTTP_200_OK
        )

    # 🔹 Password submit
    def post(self, request):
        uid = request.query_params.get("uid")
        token = request.query_params.get("token")

        if not uid or not token:
            return Response(
                {"detail": "UID and token required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user_id = urlsafe_base64_decode(uid).decode()
            user = User.objects.get(pk=user_id)
        except Exception:
            return Response(
                {"detail": "Invalid link"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not default_token_generator.check_token(user, token):
            return Response(
                {"detail": "Token expired or invalid"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if user.is_active:
            return Response(
                {"detail": "Account already activated"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = SetPasswordSerializer(
            data=request.data,
            context={"user": user}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"message": "Password set successfully. Account activated."},
            status=status.HTTP_200_OK
        )