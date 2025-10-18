from rest_framework import serializers
from api_security.models import InstrumentType

class InstrumentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstrumentType
        fields = "__all__"
