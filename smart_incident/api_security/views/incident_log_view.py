from rest_framework import viewsets
from api_security.models import IncidentLog
from api_security.serializers import IncidentLogSerializer
from api_configuration.utils import ApiBaseAuthenticationMixin, CustomPageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from ..docs import filter_incident_log_doc
from ..filters import IncidentLogFilter


class IncidentLogViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = IncidentLog.objects.all()
    serializer_class = IncidentLogSerializer
    pagination_class = CustomPageNumberPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = IncidentLogFilter

    @filter_incident_log_doc
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)