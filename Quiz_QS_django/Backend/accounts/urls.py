from django.urls import path
from accounts.views import SignUpView,SignInView,activate_user

urlpatterns = [
    path('sign-up/',SignUpView.as_view(),name='sign-up'),
    path('sign-in/',SignInView.as_view(),name='sign-in'),
    path('activate/<uidb64>/<token>/', activate_user, name='activate'),
]
