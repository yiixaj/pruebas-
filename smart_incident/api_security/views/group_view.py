from rest_framework import viewsets
from api_security.models import Group
from api_security.serializers import GroupSerializer
from api_configuration.utils import ApiBaseAuthenticationMixin, CustomPageNumberPagination

class GroupViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    pagination_class = CustomPageNumberPagination