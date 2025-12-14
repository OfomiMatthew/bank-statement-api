from django.urls import path
from .views import GenerateStatementAPIView

urlpatterns = [
    path("generate-statement/", GenerateStatementAPIView.as_view()),
]
