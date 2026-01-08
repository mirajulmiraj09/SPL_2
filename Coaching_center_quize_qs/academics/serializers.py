from rest_framework import serializers
from academics.models import ProgramCategory,Course,Subject

class ProgramCategorySerializer(serializers.ModelSerializer):
    coaching_center_name = serializers.CharField(
        source="coaching_center.center_name",
        read_only=True
    )

    class Meta:
        model = ProgramCategory
        # 👇 explicitly control fields (IMPORTANT)
        fields = [
            "id",
            "coaching_center_name",
            "category_name",
            "description",
            "created_at",
            "updated_at",
            "coaching_center",
        ]


class CourseSerializer(serializers.ModelSerializer):
    coaching_center_name = serializers.CharField(
        source="coaching_center.center_name",
        read_only=True
    )
    program_category_name = serializers.CharField(
        source="program_category.category_name",
        read_only=True
    )

    class Meta:
        model = Course
        fields = [
            "id",
            "coaching_center_name",
            "program_category",
            "program_category_name",
            "course_title",
            "description",
            "duration",
            "fee",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "coaching_center_name",
            "created_at",
            "updated_at",
        ]


class SubjectCreateSerializer(serializers.ModelSerializer):
    program_category = serializers.PrimaryKeyRelatedField(
        queryset=ProgramCategory.objects.all(),
        write_only=True
    )

    class Meta:
        model = Subject
        fields = [
            "program_category",
            "course",
            "subject_name",
            "description",
            "subject_code",
        ]

    def validate(self, attrs):
        request = self.context["request"]
        user = request.user

        program = attrs.get("program_category")
        course = attrs.get("course")

        # ❌ Block super admin / others
        if not hasattr(user, "coaching_center"):
            raise serializers.ValidationError(
                "You are not allowed to create subjects"
            )

        # Same coaching center
        if program.coaching_center != user.coaching_center:
            raise serializers.ValidationError(
                "Invalid program category"
            )

        if course.coaching_center != user.coaching_center:
            raise serializers.ValidationError(
                "Invalid course"
            )

        # 🔥 Core rule
        if course.program_category_id != program.id:
            raise serializers.ValidationError(
                "Course does not belong to selected program category"
            )

        return attrs

    def create(self, validated_data):
        validated_data.pop("program_category")  # not stored
        return super().create(validated_data)


class SubjectSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(
        source="course.course_title",
        read_only=True
    )

    class Meta:
        model = Subject
        fields = [
            "id",
            "course_title",
            "subject_name",
            "description",
            "subject_code",
            "created_at",
            "updated_at",
        ]