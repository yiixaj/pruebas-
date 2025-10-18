from django.urls import path, include
from rest_framework import routers
from .views import EmailViewSet, AlertTriggerViewSet

router = routers.DefaultRouter()
router.register(r'email', EmailViewSet)
router.register(r"alert-triggers", AlertTriggerViewSet, basename="alert-triggers")

urlpatterns = [
    path('', include(router.urls)),
]
