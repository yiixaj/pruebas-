from rest_framework import viewsets
from api_audit.serializers import LoggerSerializer
from api_audit.models import Logger
from api_configuration.utils import ApiBaseAuthenticationMixin, CustomPageNumberPagination


class LoggerViewSet(ApiBaseAuthenticationMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Logger.objects.all()
    serializer_class = LoggerSerializer
    pagination_class = CustomPageNumberPagination
