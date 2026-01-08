from django.contrib import admin
from django.core.exceptions import ValidationError
from .models import CoachingCenters


@admin.register(CoachingCenters)
class CoachingCenterAdmin(admin.ModelAdmin):

    list_display = (
        "center_name",
        "location",
        "contact_number",
        "email",
        "status",
    )

    list_filter = ("status",)
    search_fields = ("center_name", "email", "contact_number")

    # 🔐 Who can add coaching centers
    def has_add_permission(self, request):
        return request.user.role == "super_admin"

    # 🔐 Who can delete coaching centers
    def has_delete_permission(self, request, obj=None):
        return request.user.role == "super_admin"

    # 🔐 Who can change coaching centers
    def has_change_permission(self, request, obj=None):
        if request.user.role == "super_admin":
            return True

        if request.user.role == "coaching_admin":
            # Coaching admin can only change his own center
            return obj and request.user.coaching_center == obj

        return False

    # 🔍 Filter queryset (coaching admin sees only his center)
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.role == "coaching_admin":
            return qs.filter(id=request.user.coaching_center_id)
        return qs

    # 🔒 Read-only fields for coaching admin
    def get_readonly_fields(self, request, obj=None):
        if request.user.role == "coaching_admin":
            return ("status",)
        return ()
