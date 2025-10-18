from rest_framework import serializers

class UserWithGroupsRequestSerializer(serializers.Serializer):
    user_name = serializers.IntegerField()
    user_lastname = serializers.CharField()
    user_email = serializers.EmailField()
    user_password = serializers.CharField(write_only=True)
    user_enable = serializers.BooleanField()
    user_phone = serializers.CharField()
    group_ids = serializers.ListField(
        child=serializers.IntegerField(), required=True
    )