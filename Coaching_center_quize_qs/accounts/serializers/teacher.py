

from rest_framework import serializers
from accounts.models import Teacher, User, UserProfile
from accounts.utils.email import send_set_password_email


class TeacherCreateSerializer(serializers.ModelSerializer):
    # input only
    email = serializers.EmailField(write_only=True)
    phone = serializers.CharField(write_only=True)

    class Meta:
        model = Teacher
        exclude = ["user"]

    def validate(self, attrs):
        email = attrs.get("email")
        phone = attrs.get("phone")

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError(
                {"email": "A user with this email already exists."}
            )

        if User.objects.filter(phone=phone).exists():
            raise serializers.ValidationError(
                {"phone": "A user with this phone already exists."}
            )

        return attrs

    def create(self, validated_data):
        request = self.context["request"]
        creator = request.user   # coaching_admin

        if not creator.coaching_center:
            raise serializers.ValidationError(
                "Your account is not linked with any coaching center"
            )

        email = validated_data.pop("email")
        phone = validated_data.pop("phone")

        # 1️⃣ Create inactive user
        user = User.objects.create_user(
            email=email,
            phone=phone,
            role="teacher",
            coaching_center=creator.coaching_center,
            is_active=False,
            activated_by=creator
        )

        # 2️⃣ Profile
        UserProfile.objects.create(user=user)

        # 3️⃣ Teacher
        teacher = Teacher.objects.create(
            user=user,
            **validated_data
        )

        send_set_password_email(user)
      

        return teacher