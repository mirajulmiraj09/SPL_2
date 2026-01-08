from rest_framework import serializers
from Coaching_Centers.models import CoachingCenters

class CoachingCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoachingCenters
        fields = '__all__'
        # read_only_fields = ["owner","status"]