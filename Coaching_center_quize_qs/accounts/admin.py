from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserProfile, Student, Teacher, Staff


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        "id",
        "email",
        "phone",
        "role",
        "coaching_center",
        "is_active",
        "created_at",
    )
    list_display_links=["id","email"]
    list_filter = ("role", "access_type", "coaching_center")
    search_fields = ("email", "phone")
    ordering = ("-created_at",)

    # 🔑 Edit User page
    fieldsets = (
        ("Authentication", {
            "fields": ("email", "password")
        }),
        ("Personal Info", {
            "fields": ("first_name", "last_name", "phone")
        }),
        ("Role & Access", {
            "fields": ("role", "access_type", "coaching_center")
        }),
        ("Status", {
            "fields": ("is_active", "is_staff", "is_superuser")
        }),
        ("Activation", {
            "fields": ("activated_by",)
        }),
        ("Permissions", {
            "fields": ("groups", "user_permissions")
        }),
        ("Important Dates", {
            "fields": ("last_login",)
        }),
    )

    # ➕ Add User page
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "phone",
                "password1",
                "password2",
                "role",
                "access_type",
                "coaching_center",
                "is_active",
                "is_staff",
            ),
        }),
    )

    readonly_fields = ("last_login", "created_at", "updated_at")

    filter_horizontal = ("groups", "user_permissions")


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "gender")
    search_fields = ("user__email",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "class_name",
        "group_name",
        "guardian_name",
        "guardian_phone",
    )
    search_fields = ("user__email", "guardian_name")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "subject_specialization",
        "experience",
        "joining_date",
    )
    search_fields = ("user__email", "subject_specialization")


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "designation",
        "belongs_to",
        "joining_date",
    )
    list_filter = ("designation", "belongs_to")
    search_fields = ("user__email",)
