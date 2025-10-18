from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from api_authentication.serializers import LoginSerializer, login_response_schema
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class LoginView(APIView):

    @swagger_auto_schema(
        request_body=LoginSerializer,
        responses={200: openapi.Response(
            "Login exitoso", schema=login_response_schema)},
        operation_description="Autenticación de usuario con email y contraseña",
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)
