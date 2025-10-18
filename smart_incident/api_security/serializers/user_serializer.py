from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from api_security.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class UserSerializer(serializers.ModelSerializer):

    user_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('user_id', 'user_name', 'user_lastname', 'user_email',  'user_password', 'user_enable',
                  'user_phone', 'user_role', 'created_at', 'updated_at')
        ref_name = "UserSecurity"
        
    def validate_user_password(self, value):
        """ Aplica las reglas de validación de Django y el validador personalizado """
        try:
            validate_password(value)
        except ValidationError as e:
            raise serializers.ValidationError(e.messages)
        return value

    def create(self, validated_data):
        password = validated_data.pop('user_password', None)
        user = User(**validated_data)

        if password:
            self.validate_user_password(password)
            user.set_password(password)

        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('user_password', None)

        if password:
            self.validate_user_password(password)
            instance.set_password(password)

        return super().update(instance, validated_data)
