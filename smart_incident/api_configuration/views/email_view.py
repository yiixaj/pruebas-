from rest_framework import viewsets
from api_configuration.models import Email
from api_configuration.serializers import EmailSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class EmailViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = Email.objects.all()
    serializer_class = EmailSerializer
    pagination_class = CustomPageNumberPagination
