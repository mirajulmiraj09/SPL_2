from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import BatchViewSet,EnrollmentViewSet

router = DefaultRouter()
router.register("batches", BatchViewSet, basename="batches")
router.register("enrollments", EnrollmentViewSet, basename="enrollments")

urlpatterns = [
    path("", include(router.urls)),

    # 🔥 Course-wise batches
    path(
        "courses/<int:course_id>/batches/",
        BatchViewSet.as_view({"get": "list"}),
        name="course-batches"
    ),
     # 🔥 Student-wise enrollments
    path(
        "students/<int:student_id>/enrollments/",
        EnrollmentViewSet.as_view({"get": "list"}),
        name="student-enrollments"
    ),

    # 🔥 Batch-wise enrollments
    path(
        "batches/<int:batch_id>/enrollments/",
        EnrollmentViewSet.as_view({"get": "list"}),
        name="batch-enrollments"
    ),
]
