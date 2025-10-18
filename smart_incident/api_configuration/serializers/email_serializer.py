from rest_framework import serializers
from api_configuration.models import Email


class EmailSerializer(serializers.ModelSerializer):
    auth_password = serializers.CharField(write_only=True)

    class Meta:
        model = Email
        fields = '__all__'
