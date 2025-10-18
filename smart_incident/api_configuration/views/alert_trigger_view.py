from rest_framework import viewsets
from api_configuration.models.alert_trigger import AlertTrigger
from api_configuration.serializers.alert_trigger_serializer import (
    AlertTriggerSerializer,
)
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)
from rest_framework.response import Response
from rest_framework import status

class AlertTriggerViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = AlertTrigger.objects.all()
    serializer_class = AlertTriggerSerializer
    pagination_class = CustomPageNumberPagination

    def get_queryset(self):
        return AlertTrigger.objects.filter(is_active=True)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)