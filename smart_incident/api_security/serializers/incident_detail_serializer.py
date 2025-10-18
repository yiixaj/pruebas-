from rest_framework import serializers
from api_security.models import IncidentDetail
from .instrument_type_serializer import InstrumentTypeSerializer
from .entry_method_serializer import EntryMethodSerializer


class IncidentDetailSerializer(serializers.ModelSerializer):
    instrument_type = InstrumentTypeSerializer(read_only=True)
    entry_method_code = EntryMethodSerializer(read_only=True)

    class Meta:
        model = IncidentDetail
        fields = "__all__"
