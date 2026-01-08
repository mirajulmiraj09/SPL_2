from rest_framework.permissions import BasePermission

class IsOwnerOrCoachingAdminManager(BasePermission):
    """
    Allow:
    - Assigned teacher (own assignment)
    - Coaching Admin
    - Coaching Manager
    """

    def has_object_permission(self, request, view, obj):
        user = request.user

        # Admin / Manager can access everything
        if user.role in ["coaching_admin", "manager"]:
            return True

        # Teacher can access only his own assignment
        if user.role == "teacher" and obj.teacher.user == user:
            return True

        return False
