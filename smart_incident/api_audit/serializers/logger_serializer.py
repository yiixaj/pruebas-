from rest_framework import serializers
from api_audit.models import Logger


class LoggerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Logger
        fields = ('__all__')
