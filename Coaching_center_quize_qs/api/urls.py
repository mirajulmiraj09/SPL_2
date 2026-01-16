from django.urls import path,include


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path("auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("",include("accounts.urls")),
    path("",include("Coaching_Centers.urls")),
    path("",include("academics.urls")),
    path("",include("batches.urls")),
    path("",include("teaching.urls")),
    path("llm/",include("llm.urls")),
    # path("study-materials/",include("study_materials.urls")),
    # path("results/",include("results.urls")),
    # path("exam-questions/",include("exam_question.urls")),
    # path("notifications/",include("notification.urls")),

]