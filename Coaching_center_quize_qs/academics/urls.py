from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import ProgramCategoryViewSet,CourseViewSet,SubjectViewSet

router = SimpleRouter()
router.register("program-categories",ProgramCategoryViewSet,basename="program-categories")
router.register("courses", CourseViewSet, basename="courses")
router.register("subjects", SubjectViewSet, basename="subjects")

urlpatterns = [
    path("", include(router.urls)),
    path(
        "courses/<int:course_id>/subjects/",
        SubjectViewSet.as_view({"get": "list"}),
        name="course-subjects"
    ),
]