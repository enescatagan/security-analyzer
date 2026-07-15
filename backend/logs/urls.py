from django.urls import path

from .views import SecurityLogListCreateAPIView, SecurityLogSearchAPIView

urlpatterns = [
    path(
        "logs/",
        SecurityLogListCreateAPIView.as_view(),
        name="security-log-list-create",
    ),
    path(
        "logs/search/",
        SecurityLogSearchAPIView.as_view(),
        name="security-log-search",
    ),
]
