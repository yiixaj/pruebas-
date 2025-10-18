from rest_framework import viewsets
from api_security.models import Incident
from api_security.serializers import IncidentSerializer, NewIncidentSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)
from django_filters.rest_framework import DjangoFilterBackend
from ..docs import filter_incident_doc
from ..filters import IncidentFilter


class IncidentViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    pagination_class = CustomPageNumberPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = IncidentFilter

    def get_serializer_class(self):
        """Usa un serializer diferente solo en create"""
        if self.action in ["create", "update", "partial_update"]:
            return NewIncidentSerializer
        return super().get_serializer_class()

    @filter_incident_doc
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)