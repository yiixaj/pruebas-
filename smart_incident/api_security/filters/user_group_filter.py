from django_filters import FilterSet
from api_security.models import UserGroup


class UserGroupFilter(FilterSet):

    class Meta:
        model = UserGroup
        fields = {
            "user_id": ["exact"],
            "group_id": ["exact"],
        }
