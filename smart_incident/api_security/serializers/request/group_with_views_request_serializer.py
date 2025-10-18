from rest_framework import serializers

class GroupWithViewsRequestSerializer(serializers.Serializer):
    group_name = serializers.CharField()
    group_enable = serializers.BooleanField()
    not_editable = serializers.BooleanField()
    view_ids = serializers.ListField(
        child=serializers.IntegerField(), required=True)
