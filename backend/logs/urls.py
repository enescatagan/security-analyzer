from django.urls import path

from .views import SecurityLogListCreateAPIView

urlpatterns = [
    path(
        "logs/",
        SecurityLogListCreateAPIView.as_view(),
        name="security-log-list-create",
    ),
]
