from rest_framework import serializers
from drf_yasg import openapi

from ..services import OAuthService


class OAuthCallbackSerializer(serializers.Serializer):
    code = serializers.CharField(required=True)
    state = serializers.CharField(required=True)
