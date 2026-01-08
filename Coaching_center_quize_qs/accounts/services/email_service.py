
from django.core.mail import send_mail
from django.conf import settings


def send_activation_email(email, activation_link):
    subject = "Activate your account"
    message = f"""
    Welcome!

Please click the link below to activate your account:

{activation_link}

If you did not request this, ignore this email.
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )
