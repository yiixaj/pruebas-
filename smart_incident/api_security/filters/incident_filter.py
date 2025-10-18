from django_filters import FilterSet
from api_security.models import Incident


class IncidentFilter(FilterSet):

    class Meta:
        model = Incident
        fields = {
            "cluster": ["exact"],
            "incident_type": ["exact"],
            "severity": ["exact"],
        }
