from rest_framework import serializers
from api_audit.models.alert_trigger_log import AlertTriggerLog


class AlertTriggerLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = AlertTriggerLog
        fields = "__all__"
