from rest_framework import serializers
from api_security.serializers import GroupSerializer, ViewSerializer

class GroupWithViewsResponseSerializer(serializers.Serializer):
    group = GroupSerializer()
    assigned_views = ViewSerializer(many=True)
