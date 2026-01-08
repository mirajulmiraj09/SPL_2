# llm/urls.py
from django.urls import path
from .views import GenerateQuestionCreateAPIView

urlpatterns = [
    path("generate-question/",GenerateQuestionCreateAPIView.as_view(),name="generate-question"),
]
