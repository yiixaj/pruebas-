from rest_framework import viewsets
from api_security.models import IncidentDetail
from api_security.serializers import IncidentDetailSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)
from django_filters.rest_framework import DjangoFilterBackend
from ..docs import filter_incident_detail_doc
from ..filters import IncidentDetailFilter


class IncidentDetailViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = IncidentDetail.objects.all()
    serializer_class = IncidentDetailSerializer
    pagination_class = CustomPageNumberPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = IncidentDetailFilter

    @filter_incident_detail_doc
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
