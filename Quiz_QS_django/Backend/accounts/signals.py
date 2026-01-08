# from django.dispatch import receiver
# from django.db.models.signals import post_save
# from accounts.models import User
# from django.contrib.auth.tokens import default_token_generator
# from django.conf import settings
# from django.core.mail import send_mail


# accounts/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


@receiver(post_save, sender=User)
def send_activation_email(sender, instance, created, **kwargs):
    if created and not instance.is_active:
        # ✅ Token generated after the user is saved
        token = default_token_generator.make_token(instance)
        uidb64 = urlsafe_base64_encode(force_bytes(instance.pk))

        activation_link = f"{settings.FRONTEND_URL}/accounts/activate/{uidb64}/{token}/"

        subject = "Activate Your Account"
        message = f"Hi {instance.email},\n\nPlease click the link below to activate your account:\n{activation_link}\n\nThank you!"

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [instance.email],
            fail_silently=False,
        )