from django.core.mail import send_mail
from django.conf import settings
from accounts.models import User
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from accounts.services.tokens import generate_activation_token
from accounts.utils.url_builder import build_set_password_url

def send_coaching_admin_apply_email(recipients, coaching_center):

    admin_user = User.objects.filter(
        coaching_center=coaching_center,
        role="coaching_admin"
    ).first()

    subject = "New Coaching Admin Application"

    message = f"""
A new coaching admin application has been submitted.

Admin Email: {admin_user.email if admin_user else "N/A"}
Admin Phone: {admin_user.phone if admin_user else "N/A"}

Coaching Center Name: {coaching_center.center_name}
Coaching Center Email: {coaching_center.email}
Coaching Center Contact: {coaching_center.contact_number}

Please review and approve it from admin panel.
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        recipients,
        fail_silently=False,
    )


def send_set_password_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)

    link = build_set_password_url(uid, token)

    subject = "Set your password"
    message = f"""
Hello {user.email},

Your coaching admin account has been approved.
Please set your password using the link below:

{link}

This link will expire automatically.
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=False
    )