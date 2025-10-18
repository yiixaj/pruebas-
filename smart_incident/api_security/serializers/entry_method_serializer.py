from rest_framework import serializers
from api_security.models import EntryMethod

class EntryMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = EntryMethod
        fields = "__all__"
