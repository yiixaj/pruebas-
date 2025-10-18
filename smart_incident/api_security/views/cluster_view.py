from rest_framework import viewsets
from api_security.models import Cluster
from api_security.serializers import ClusterSerializer
from api_configuration.utils import ApiBaseAuthenticationMixin, CustomPageNumberPagination

class ClusterViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = Cluster.objects.all().order_by('cluster_id')
    serializer_class = ClusterSerializer
    pagination_class = CustomPageNumberPagination