from rest_framework.generics import ListAPIView
from api_audit.models import AlertTriggerLog
from api_audit.serializers import AlertTriggerLogSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)


class AlertTriggerLogViewSet(ApiBaseAuthenticationMixin, ListAPIView):
    queryset = AlertTriggerLog.objects.all().order_by("-executed_at")
    serializer_class = AlertTriggerLogSerializer
    pagination_class = CustomPageNumberPagination
