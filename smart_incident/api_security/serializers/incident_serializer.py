from rest_framework import serializers
from api_security.models import Incident, Team, BusinessUnit

from .team_serializer import GeneralTeamSerializer
from .business_unit_serializer import BusinessUnitSerializer
from .cluster_serializer import ClusterSerializer

class IncidentSerializer(serializers.ModelSerializer):
    assigned_to = GeneralTeamSerializer(read_only=True)
    business_unit = BusinessUnitSerializer(read_only=True)
    cluster = ClusterSerializer(read_only=True)
    incident_type_label = serializers.CharField(
        source="get_incident_type_display", read_only=True
    )
    severity_label = serializers.CharField(
        source="get_severity_display", read_only=True
    )

    class Meta:
        model = Incident
        fields = "__all__"


class NewIncidentSerializer(serializers.ModelSerializer):
    assigned_to = serializers.PrimaryKeyRelatedField(queryset=Team.objects.all())
    business_unit = serializers.PrimaryKeyRelatedField(
        queryset=BusinessUnit.objects.all()
    )

    class Meta:
        model = Incident
        fields = "__all__"

    def validate_assigned_to_id(self, obj):
        """Validar si el equipo existe"""
        if not Team.objects.filter(team_id=obj.assigned_to).exists():
            raise serializers.ValidationError(
                f"El equipo con el ID {obj.assigned_to} proporcionado no existe"
            )
        return obj

    def validate_business_id(self, obj):
        """Validar si la unidad de negocio existe"""
        if not BusinessUnit.objects.filter(
            business_unit_id=obj.business_unit
        ).exists():
            raise serializers.ValidationError(
                f"La unidad de negocio con el ID {obj.business_unit} proporcionado no existe"
            )
        return obj
