from rest_framework import viewsets
from api_security.models import GroupView
from api_security.serializers import GroupViewSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class GroupViewViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = GroupView.objects.all()
    serializer_class = GroupViewSerializer
    pagination_class = CustomPageNumberPagination
