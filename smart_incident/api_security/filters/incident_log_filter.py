from django_filters import FilterSet
from api_security.models import IncidentLog


class IncidentLogFilter(FilterSet):

    class Meta:
        model = IncidentLog
        fields = {
            "incident_id": ["exact"],
        }
