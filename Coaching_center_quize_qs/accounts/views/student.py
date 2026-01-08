from rest_framework.generics import CreateAPIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from accounts.serializers.student import StudentRegisterSerializer,StudentCreateByStaffSerializer
from accounts.permisssions import IsCoachingAdminOrManager
from accounts.models import Student

class StudentRegisterView(CreateAPIView):
    serializer_class = StudentRegisterSerializer
    permission_classes = [AllowAny]

    def create(self,request,*args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response(
            {
                "message":"Registration successful. Please check your email to activate your account.",
                    "data": {
                        "email":user.email,
                        "phone":user.phone,
                        "role":user.role
                    }
            },
            status=status.HTTP_201_CREATED
        )


class StudentCreateByStaffView(CreateAPIView):
    serializer_class = StudentCreateByStaffSerializer
    permission_classes = [IsCoachingAdminOrManager]

    def get_queryset(self):
        return Student.objects.none()