from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from accounts.models import User, Student, UserProfile
from accounts.services.tokens import generate_activation_token
from accounts.services.email_service import send_activation_email
from accounts.utils.url_builder import build_activation_url
from django.db import IntegrityError, transaction
from accounts.utils.email import send_set_password_email


class StudentRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    email = serializers.EmailField(
        validators = [UniqueValidator(queryset=User.objects.all())]
    )
    phone = serializers.CharField(
        validators = [UniqueValidator(queryset=User.objects.all())]
    )

    class Meta:
        model = User
        fields = ["email", "phone", "password","password2"]

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError("Password do not match!")        
        return attrs

    def create(self, validated_data):
        try:
            with transaction.atomic():
                user = User.objects.create_user(
                    email=validated_data["email"],
                    phone=validated_data["phone"],
                    password=validated_data["password"],
                    role="student",
                    is_active=False
                )
                UserProfile.objects.create(user=user)
        except IntegrityError:
            raise serializers.ValidationError(
                "User with this email or phone already exists."
            )
        
        uid ,token = generate_activation_token(user)
        activation_link = build_activation_url(uid,token)
        send_activation_email(user.email,activation_link)
        return user

class StudentCreateByStaffSerializer(serializers.ModelSerializer):
    # input only
    email = serializers.EmailField(write_only=True)
    phone = serializers.CharField(write_only=True)

    class Meta:
        model = Student
        exclude = ["user"]

    def validate(self, attrs):
        email = attrs.get("email")
        phone = attrs.get("phone")

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({"email": "Email already exists."})

        if User.objects.filter(phone=phone).exists():
            raise serializers.ValidationError({"phone": "Phone already exists."})

        return attrs

    def create(self, validated_data):
        request = self.context["request"]
        staff_user = request.user  # coaching_admin or manager

        # 🔴 must belong to coaching center
        if not staff_user.coaching_center:
            raise serializers.ValidationError(
                "Your account is not linked with any coaching center"
            )

        email = validated_data.pop("email")
        phone = validated_data.pop("phone")

        # 1️⃣ Create student user
        user = User.objects.create_user(
            email=email,
            phone=phone,
            role="student",
            coaching_center=staff_user.coaching_center,
            is_active=False
        )

        # 2️⃣ Profile
        UserProfile.objects.create(user=user)

        # 3️⃣ Student profile
        student = Student.objects.create(
            user=user,
            **validated_data
        )

        send_set_password_email(user)

        return student
