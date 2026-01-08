from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated
from accounts.permisssions import IsCoachingAdmin
from accounts.models import Teacher
from accounts.serializers.teacher import TeacherCreateSerializer

class TeacherCreateView(CreateAPIView):
    queryset = Teacher.objects.all()   # ✅ required
    serializer_class = TeacherCreateSerializer
    permission_classes = [IsAuthenticated, IsCoachingAdmin]