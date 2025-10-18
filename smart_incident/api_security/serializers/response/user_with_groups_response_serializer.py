from rest_framework import serializers
from api_security.serializers import UserSerializer, GroupSerializer

class UserWithGroupsResponseSerializer(serializers.Serializer):
    user = UserSerializer()
    assigned_groups = GroupSerializer(many=True)
