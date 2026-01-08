from rest_framework import serializers
from accounts.models import User

class UserReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id", "email", "phone", "role",
            "access_type", "is_active", "created_at"
        ]
