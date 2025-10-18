from rest_framework import serializers
from api_security.models import IncidentLog, Incident
from api_security.models import User
from .user_serializer import UserSerializer

class IncidentLogSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='user', write_only=True  # para el POST
    )
    state_incident = serializers.CharField(max_length=2, write_only=True, required=False)

    class Meta:
        model = IncidentLog
        fields = "__all__"

    def create(self, validated_data):
        state_incident = validated_data.pop('state_incident', None)
        #resolve = validated_data.pop('resolve_incident', False)
        # Creamos el log
        incident_log = super().create(validated_data)
        # Cambiar estado del incidente si es válido
        if state_incident:
            incident = incident_log.incident
            incident.status = state_incident
            incident.save()
            #if incident.status in [Incident.NEW, Incident.IN_PROGRESS]:
            #    incident.status = Incident.RESOLVED
            #    incident.save()
            #else:
            #    raise serializers.ValidationError({
            #        "incident": f"No se puede resolver un incidente con estado actual '{incident.get_status_display()}'"
            #    })
        return incident_log
