from rest_framework import serializers
from accounts.models import User, Staff, UserProfile
from accounts.utils.email import send_set_password_email

class StaffCreateSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(write_only=True)
    phone = serializers.CharField(write_only=True)

    class Meta:
        model = Staff
        exclude = ["user"]

    def validate_phone(self, value):
        if User.objects.filter(phone=value).exists():
            raise serializers.ValidationError(
                "This phone number is already registered."
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get("request")
        if not request:
            return

        user = request.user

        # 🔐 Form level control
        if user.role == "coaching_admin":
            self.fields["designation"].choices = [
                ("manager", "Manager")
            ]
            self.fields["belongs_to"].initial = "center"
            self.fields["belongs_to"].read_only = True

        # 🔐 Super Admin
        elif user.role == "super_admin":
            self.fields["designation"].choices = [
                ("super_admin_staff", "Super Admin Staff")
            ]
            self.fields["belongs_to"].initial = "platform"
            self.fields["belongs_to"].read_only = True

    def validate(self, attrs):
        request = self.context["request"]
        creator = request.user

        designation = attrs.get("designation")

        # 🔒 Hard validation (security)
        if creator.role == "coaching_admin" and designation != "manager":
            raise serializers.ValidationError(
                "Coaching admin can only create manager."
            )

        if creator.role == "super_admin" and designation != "super_admin_staff":
            raise serializers.ValidationError(
                "Super admin can only create staff."
            )

        return attrs

    def create(self, validated_data):
        request = self.context["request"]
        creator = request.user

        email = validated_data.pop("email")
        phone = validated_data.pop("phone")

        # 🔐 Role based logic
        if creator.role == "super_admin":
            user_role = "is_staff"
            is_staff = True
            user_role = "super_admin_staff"
            coaching_center = None
            belongs_to = "platform"

        elif creator.role == "coaching_admin":
            user_role = "manager"
            is_staff = False
            coaching_center = creator.coaching_center
            belongs_to = "center"

        else:
            raise serializers.ValidationError("Permission denied.")

        # 1️⃣ Create User
        user = User.objects.create_user(
            email=email,
            phone=phone,
            role=user_role,
            is_staff=is_staff,
            is_active=False,
            coaching_center=coaching_center,
            activated_by=creator
        )

        # 2️⃣ Profile
        UserProfile.objects.create(user=user)

        # 3️⃣ Staff
        staff = Staff.objects.create(
            user=user,
            belongs_to=belongs_to,   # ✅ NOW defined
            **validated_data
        )
        send_set_password_email(user)
        return staff

