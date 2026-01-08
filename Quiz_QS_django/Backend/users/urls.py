from django.urls import path,include
from users.views import profileView

app_name = 'users'

urlpatterns = [
    path('profile/',profileView,name='profile')
]
