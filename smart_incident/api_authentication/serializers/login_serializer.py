from rest_framework import serializers, status
from rest_framework_simplejwt.tokens import RefreshToken
from api_configuration.utils.custom_validation_error import CustomValidationError
from .user_serializer import UserSerializer
from django.utils import timezone
from drf_yasg import openapi
from django.contrib.auth import authenticate


class LoginSerializer(serializers.Serializer):
    user_email = serializers.EmailField()
    user_password = serializers.CharField(write_only=True)

    def validate(self, data):
        user_email = data.get('user_email')
        user_password = data.get('user_password')

        # Autenticar al usuario
        user = authenticate(user_email=user_email, password=user_password)

        if user is None:
            raise CustomValidationError({"message": "Credenciales inválidas"},
                                        status.HTTP_401_UNAUTHORIZED)

        # Generar tokens JWT
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)

        # Serializar el usuario
        user_data = UserSerializer(user).data

        # Actualizar last_login
        user.last_login = timezone.now()
        user.save()

        return {
            'status': 'success',
            'data': {
                'user': user_data,
                'tokens': {
                    'refresh': str(refresh),
                    'access': access_token,
                }
            }
        }


login_response_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'status': openapi.Schema(type=openapi.TYPE_STRING),
        'data': openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'user': openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'user_id': openapi.Schema(type=openapi.TYPE_INTEGER),
                        'user_name': openapi.Schema(type=openapi.TYPE_STRING),
                        'user_lastname': openapi.Schema(type=openapi.TYPE_STRING),
                        'user_email': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_EMAIL),
                    },
                ),
                'tokens': openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'refresh': openapi.Schema(type=openapi.TYPE_STRING),
                        'access': openapi.Schema(type=openapi.TYPE_STRING),
                    }
                )
            }
        )
    }
)
