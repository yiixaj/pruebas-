from django_filters import FilterSet
from api_security.models import IncidentDetail


class IncidentDetailFilter(FilterSet):

    class Meta:
        model = IncidentDetail
        fields = {
            "incident_id": ["exact"],
        }
