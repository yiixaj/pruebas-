from django.urls import path, include
from rest_framework import routers
from .views import LoggerViewSet, AlertTriggerLogViewSet

router = routers.DefaultRouter()
router.register(r"loggers", LoggerViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path(
        "alert-trigger-logs/",
        AlertTriggerLogViewSet.as_view(),
        name="alert-trigger-logs",
    ),
]
