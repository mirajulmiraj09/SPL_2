from rest_framework import serializers

class GenerateQuestionSerializer(serializers.Serializer):
    subject_id = serializers.IntegerField()
    course_id = serializers.IntegerField()
    difficulty = serializers.ChoiceField(
        choices=['easy', 'medium', 'hard']
    )
    context = serializers.CharField()
    question_type = serializers.ChoiceField(
        choices=['mcq', 'descriptive']
    )
