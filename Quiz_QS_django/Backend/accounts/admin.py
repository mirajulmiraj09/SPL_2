from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from accounts.models import User,TeacherProfile,StudentProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'role_badge', 'nationality_display', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('role', 'is_staff', 'is_active', 'nationality')  
    search_fields = ('email', 'phone_number', 'address')
    ordering = ('email',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {
            'fields': ('role', 'phone_number', 'address', 'date_of_birth', 'gender', 'nationality')
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'role', 'is_staff', 'is_active'),
        }),
    )

    filter_horizontal = ('groups', 'user_permissions',)

    def role_badge(self, obj):
        colors = {'Teacher': '#27ae60', 'Student': '#3498db', 'Admin': '#e74c3c'}
        color = colors.get(obj.role, '#95a5a6')
        return format_html(
            '<span style="background:{}; color:white; padding:3px 8px; border-radius:4px; font-size:11px;">{}</span>',
            color, obj.role
        )
    role_badge.short_description = 'Role'

    def nationality_display(self, obj):
        if obj.nationality:
            return format_html(
                '<span title="{}">{}</span> <strong>{}</strong>',
                obj.nationality.code,
                obj.nationality.flag,  
                obj.nationality.name  
            )
        return "-"
    nationality_display.short_description = 'Nationality'



@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'designation','image']

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'roll_no', 'program', 'semester','image']
    