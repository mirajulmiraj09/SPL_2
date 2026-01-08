from rest_framework.permissions import BasePermission

class IsCoachingAdmin(BasePermission):
    message = "You can not access this."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "coaching_admin"
        )