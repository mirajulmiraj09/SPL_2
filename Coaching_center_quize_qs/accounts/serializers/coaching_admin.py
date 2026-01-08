from rest_framework import serializers
from accounts.models import User, UserProfile
from Coaching_Centers.models import CoachingCenters


class CoachingAdminApplySerializer(serializers.ModelSerializer):
    admin_email = serializers.EmailField(write_only=True)
    admin_phone = serializers.CharField(max_length=15, write_only=True)

    access_type = serializers.ChoiceField(
        choices=User.ACCESS_CHOICES,
        write_only=True,
        required=True
    )

    class Meta:
        model = CoachingCenters
        fields = [
            "center_name",
            "location",
            "contact_number",
            "email",
            "admin_email",
            "admin_phone",
            "access_type",
        ]

    # 🔒 Email uniqueness
    def validate_admin_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This admin email is already registered."
            )
        return value

    # 🔒 Phone uniqueness
    def validate_admin_phone(self, value):
        if User.objects.filter(phone=value).exists():
            raise serializers.ValidationError(
                "This admin phone number is already registered."
            )
        return value

    # 🔥 MUST select PAID
    def validate_access_type(self, value):
        if value != "paid":
            raise serializers.ValidationError(
                "You must select the PAID plan to apply."
            )
        return value

    def create(self, validated_data):
        admin_email = validated_data.pop("admin_email")
        admin_phone = validated_data.pop("admin_phone")
        access_type = validated_data.pop("access_type")  # always 'paid'

        # 1️⃣ Create coaching admin (PAID only)
        user = User.objects.create_user(
            email=admin_email,
            phone=admin_phone,
            role="coaching_admin",
            access_type=access_type,  # paid
            is_active=False
        )

        # 2️⃣ Profile
        UserProfile.objects.create(user=user)

        # 3️⃣ Coaching center
        coaching_center = CoachingCenters.objects.create(
            **validated_data
        )

        # 4️⃣ Link
        user.coaching_center = coaching_center
        user.save(update_fields=["coaching_center"])

        return coaching_center



class CoachingAdminApproveSerializer(serializers.Serializer):
    """
    This serializer is only for validation.
    No model creation here.
    """
    approve = serializers.BooleanField(default=True)