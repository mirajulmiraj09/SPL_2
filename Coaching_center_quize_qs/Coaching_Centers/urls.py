from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CoachingCenterViewSet

router = DefaultRouter()
router.register(
    r"coaching-centers",
    CoachingCenterViewSet,
    basename="coaching-centers"
)

urlpatterns = [
    path("", include(router.urls)),
]