from rest_framework import serializers
from api_configuration.models import AlertTrigger


class AlertTriggerSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlertTrigger
        fields = "__all__"
