from rest_framework import viewsets
from api_security.models import View
from api_security.serializers import ViewSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class ViewViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = View.objects.all()
    serializer_class = ViewSerializer
    pagination_class = CustomPageNumberPagination
