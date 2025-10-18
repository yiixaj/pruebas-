from rest_framework import viewsets
from api_security.models import BusinessUnit
from api_security.serializers import BusinessUnitSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class BusinessUnitViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = BusinessUnitSerializer
    pagination_class = CustomPageNumberPagination
