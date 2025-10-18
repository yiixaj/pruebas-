from rest_framework import viewsets, pagination
from api_security.models import User
from api_security.serializers import UserSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class UserViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = CustomPageNumberPagination
