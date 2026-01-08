from django.urls import path
from accounts.views.auth import LoginView, SetPasswordView,MeView,LogoutView
from accounts.views.student import StudentRegisterView,StudentCreateByStaffView
from accounts.views.teacher import TeacherCreateView
from accounts.views.staff import StaffCreateView
from accounts.views.coaching_admin import CoachingAdminApplyView,CoachingAdminApproveView
from accounts.views.profile import ProfileView
from accounts.views.auth import ActivationAccountView

urlpatterns = [
    path("activate/<uid>/<token>/", ActivationAccountView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/me/", MeView.as_view(), name="auth-me"),
    path("auth/logout/", LogoutView.as_view()),
    path("auth/set-password/", SetPasswordView.as_view()),
    path("students/register/", StudentRegisterView.as_view()),
    path("students/create/", StudentCreateByStaffView.as_view()),
    path("coaching-admin/apply/",CoachingAdminApplyView.as_view(),name="coaching-admin-apply"),
    path("teachers/create/", TeacherCreateView.as_view()),
    path("staff/create/", StaffCreateView.as_view()),
    path("profile/", ProfileView.as_view()),

    path(
        "coaching-admin/<int:center_id>/approve/",
        CoachingAdminApproveView.as_view(),
        name="coaching-admin-approve"
    ),
    path("set-password/",
    SetPasswordView.as_view(),
    name="set-password"
)
]
