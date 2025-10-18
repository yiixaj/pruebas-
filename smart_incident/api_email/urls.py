from django.urls import path, include
from rest_framework import routers

from .views import (
    EmailTemplateViewSet,
    EmailTemplatePreviewView,
    EmailSimulateAlertTriggerTestView,
)

router = routers.DefaultRouter()
router.register(r"email-template", EmailTemplateViewSet, basename="email-template")

urlpatterns = [
    path(
        "email-template/preview/",
        EmailTemplatePreviewView.as_view(),
        name="email-template-preview",
    ),
    path(
        "email-alert-test/<int:pk>/",
        EmailSimulateAlertTriggerTestView.as_view(),
        name="email-alert-test",
    ),
    path("", include(router.urls)),
]
