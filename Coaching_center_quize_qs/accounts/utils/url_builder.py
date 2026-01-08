from django.conf import settings

def build_activation_url(uid, token):
    return f"{settings.FRONTEND_BASE_URL}/activate/{uid}/{token}/"

def build_set_password_url(uid, token):
    return f"{settings.FRONTEND_BASE_URL}/auth/set-password/?uid={uid}&token={token}"