from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import redirect

from api_security.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from ..serializers.user_serializer import UserSerializer
from ..services import OAuthService

from ..docs import oauth_login_doc, oauth_callback_doc

from ..serializers import OAuthCallbackSerializer
from ..services import UserService


class OAuthLoginView(APIView):
    """Redirecciona a la url de autenticación para cada proveedor OAuth"""

    @oauth_login_doc
    def get(self, request, provider):
        if provider not in OAuthService.PROVIDERS:
            return Response(
                {"error": "Proveedor no válido"}, status=status.HTTP_400_BAD_REQUEST
            )

        # Redirección inicial a la URL de autenticación
        auth_url = OAuthService.get_auth_url(request, provider)

        # Detectar si la petición viene desde Swagger
        accept_header = request.headers.get("Accept", "").lower()
        if "application/json" in accept_header:
            return Response({"auth_url": auth_url}, status=status.HTTP_200_OK)

        # Si no es Swagger, hacer la redirección normal
        return redirect(auth_url)


class OAuthCallbackView(APIView):
    """Maneja la autenticación para cada proveedor OAuth"""

    @oauth_callback_doc
    def get(self, request, provider):
        if provider not in OAuthService.PROVIDERS:
            return Response(
                {"error": "Proveedor no válido"}, status=status.HTTP_400_BAD_REQUEST
            )

        # Extraer los datos de la consulta (GET)
        code = request.GET.get("code")
        state = request.GET.get("state")

        callback_data = {
            "code": code,
            "state": state,
        }

        # Callback: Intercambia el código por un access_token
        serializer = OAuthCallbackSerializer(data=callback_data)
        serializer.is_valid(raise_exception=True)

        try:
            token_data = OAuthService.exchange_code_for_token(
                request,
                provider,
                serializer.validated_data["code"],
                serializer.validated_data["state"],
            )

            if "access_token" not in token_data:
                return Response(
                    {"error": "No se pudo obtener el token"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Obtiene información del usuario
            user_info = OAuthService.get_user_info(provider, token_data["access_token"])

            if not user_info:
                return Response(
                    {"error": "Token inválido o expirado"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Obtención o creación de usuario en base
            user = UserService.get_or_create_user_oauth(user_info)

            # Generar y devolver JWT Token
            refresh = RefreshToken.for_user(user)

            # Serializar el usuario
            user_serialized = UserSerializer(user).data

            return Response(
                {
                    "status": "success",
                    "data": {
                        "user": user_serialized,
                        "tokens": {
                            "refresh": str(refresh),
                            "access": str(refresh.access_token),
                        },
                    },
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
