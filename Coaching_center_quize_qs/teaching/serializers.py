from rest_framework import serializers
from .models import TeachingAssignment

class TeachingAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeachingAssignment
        fields = [
            "id",
            "teacher",
            "subject",
            "batch",
            "role",
            "class_type",
            "class_day",
            "start_time",
            "end_time",
            "is_active",
            "assigned_date",
            "remarks",
        ]
        read_only_fields = ["assigned_date"]

    def validate(self, data):
        """
        Only one active lead teacher per subject + batch
        """
        role = data.get("role")
        is_active = data.get("is_active", True)
        subject = data.get("subject")
        batch = data.get("batch")

        if role == "lead" and is_active:
            qs = TeachingAssignment.objects.filter(
                subject=subject,
                batch=batch,
                role="lead",
                is_active=True,
            )

            if self.instance:
                qs = qs.exclude(id=self.instance.id)

            if qs.exists():
                raise serializers.ValidationError(
                    "Only one active lead teacher allowed per subject & batch."
                )

        return data
