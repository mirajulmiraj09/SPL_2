from rest_framework import serializers
from .models import Batch,Enrollment,Course

class BatchCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = [
            "course",
            "batch_name",
            "batch_code",
            "start_date",
            "end_date",
            "current_schedule",
            "batch_type",
            "status",
            "max_students",
        ]

    def validate(self, attrs):
        request = self.context["request"]
        user = request.user
        course = attrs.get("course")

        if not hasattr(user, "coaching_center"):
            raise serializers.ValidationError("You are not allowed")

        if course.coaching_center != user.coaching_center:
            raise serializers.ValidationError(
                "Invalid course for your coaching center"
            )

        return attrs

    def create(self, validated_data):
        user = self.context["request"].user
        validated_data["coaching_center"] = user.coaching_center
        return super().create(validated_data)

class BatchSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(
        source="course.course_title",
        read_only=True
    )

    class Meta:
        model = Batch
        fields = [
            "id",
            "batch_name",
            "batch_code",
            "course_title",
            "start_date",
            "end_date",
            "batch_type",
            "status",
            "max_students",
            "current_students",
            "created_at",
            "updated_at",
        ]


class EnrollmentCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Enrollment
        fields = [
            "id",
            "student",
            "coaching_center",
            "program_category",
            "batch",
            "status",
        ]
        read_only_fields = ["status"]

    def validate(self, attrs):
        batch = attrs["batch"]
        program = attrs["program_category"]
        coaching_center = attrs["coaching_center"]

        # batch → coaching center
        if batch.coaching_center_id != coaching_center.id:
            raise serializers.ValidationError(
                "Batch does not belong to this coaching center."
            )

        # program → course
        if batch.course.program_category_id != program.id:
            raise serializers.ValidationError(
                "Course does not belong to selected program category."
            )

        # capacity
        if batch.current_students >= batch.max_students:
            raise serializers.ValidationError(
                "Batch is already full."
            )

        return attrs

    def create(self, validated_data):
        batch = validated_data["batch"]

        enrollment = Enrollment.objects.create(
            student=validated_data["student"],
            coaching_center=validated_data["coaching_center"],
            program_category=validated_data["program_category"],
            batch=batch,
            course=batch.course,     # ✅ AUTO
        )

        batch.current_students += 1
        batch.save()

        return enrollment

class EnrollmentSerializer(serializers.ModelSerializer):
    student_email = serializers.CharField(source="student.email", read_only=True)
    program_name = serializers.CharField(
        source="program_category.category_name",
        read_only=True
    )
    course_title = serializers.CharField(source="course.course_title", read_only=True)
    batch_name = serializers.CharField(source="batch.batch_name", read_only=True)

    class Meta:
        model = Enrollment
        fields = [
            "id",
            "student_email",
            "program_name",
            "course_title",
            "batch_name",
            "status",
            "enrollment_date",
        ]


class EnrollmentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ["status"]