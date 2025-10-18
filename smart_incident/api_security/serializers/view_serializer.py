from rest_framework import serializers
from api_security.models import View


class ViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = View
        fields = ('__all__')
