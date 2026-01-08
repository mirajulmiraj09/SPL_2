from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from accounts.models import User
from rest_framework_simplejwt.tokens import RefreshToken,TokenError
from django.contrib.auth.password_validation import validate_password

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        user = authenticate(
            email=attrs["email"],
            password=attrs["password"]
        )
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        if not user.is_active:
            raise serializers.ValidationError("Account not active")
        attrs["user"] = user
        return attrs

class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def save(self, **kwargs):
        try:
            token = RefreshToken(self.validated_data["refresh"])
            token.blacklist()
        except TokenError:
            # token already blacklisted → ignore
            pass




class MeSerializer(serializers.ModelSerializer):
    coaching_center_name = serializers.CharField(
        source="coaching_center.center_name",
        read_only=True
    )

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "phone",
            "role",
            "access_type",
            "is_active",
            "coaching_center",
            "coaching_center_name",
        ]

class SetPasswordSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError("Passwords do not match")
        return attrs

    def save(self, **kwargs):
        user = self.context["user"]

        user.set_password(self.validated_data["password"])
        user.is_active = True
        user.save(update_fields=["password", "is_active"])

        return user