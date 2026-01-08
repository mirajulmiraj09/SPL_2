from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TeachingAssignmentViewSet

router = DefaultRouter()
router.register(
    'teaching-assignments',
    TeachingAssignmentViewSet,
    basename='teaching-assignment'
)

urlpatterns = [
    path('', include(router.urls)),
]
