from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from accounts.models import User
from accounts.services.token_service import TokenService
from django.contrib.auth.tokens import default_token_generator

class ActivateAccountAPIView(GenericAPIView):
    permission_classes = [AllowAny]

    def get(self, request, uid, token):
        try:
            user_id = TokenService.decode_uid(uid)
            user = User.objects.get(pk=user_id)
        except Exception:
            return Response({"error": "Invalid activation link"}, status=400)

        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save(update_fields=["is_active"])
            return Response({"message": "Account activated successfully"})

        return Response({"error": "Activation link expired"}, status=400)
