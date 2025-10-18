import requests
import urllib.parse
from django.conf import settings
from rest_framework.exceptions import APIException

import uuid


class OAuthService:
    PROVIDERS = {
        "google": {
            "auth_url": "https://accounts.google.com/o/oauth2/v2/auth",
            "token_url": "https://oauth2.googleapis.com/token",
            "user_info_url": "https://www.googleapis.com/oauth2/v2/userinfo",
            "client_id": settings.GOOGLE_CLIENT_ID,
            "client_secret": settings.GOOGLE_CLIENT_SECRET,
            "redirect_uri": settings.GOOGLE_REDIRECT_URI,
            "scope": "openid profile email",
        },
        "facebook": {
            "auth_url": "https://www.facebook.com/v22.0/dialog/oauth",
            "token_url": "https://graph.facebook.com/v22.0/oauth/access_token",
            "user_info_url": "https://graph.facebook.com/me?fields=id,name,email",
            "client_id": settings.FACEBOOK_APP_ID,
            "client_secret": settings.FACEBOOK_APP_SECRET,
            "redirect_uri": settings.FACEBOOK_REDIRECT_URI,
            "scope": "public_profile,email",
        },
        # "entra_id": {
        #     "auth_url": "https://login.microsoftonline.com/common/oauth2/v2.0/authorize",
        #     "token_url": "https://login.microsoftonline.com/common/oauth2/v2.0/token",
        #     "user_info_url": "https://graph.microsoft.com/v1.0/me",
        #     "client_id": settings.ENTRA_ID_CLIENT_ID,
        #     "client_secret": settings.ENTRA_ID_CLIENT_SECRET,
        #     "redirect_uri": settings.ENTRA_ID_REDIRECT_URI,
        #     "scope": "openid profile email",
        # },
    }

    @classmethod
    def get_auth_url(cls, request, provider):
        """Genera la URL de autenticación para cada tipo de OAuth"""
        provider_data = cls.PROVIDERS.get(provider)

        if not provider_data:
            raise ValueError("Proveedor OAuth no válido")

        state = str(uuid.uuid4())
        request.session["oauth_state"] = state

        params = {
            "client_id": provider_data["client_id"],
            "redirect_uri": provider_data["redirect_uri"],
            "scope": provider_data["scope"],
            "response_type": "code",
            "state": state,
        }

        return f"{provider_data['auth_url']}?{urllib.parse.urlencode(params)}"

    @classmethod
    def exchange_code_for_token(cls, request, provider, code, state_received):
        """Intercambia el código de OAuth por un access_token después de validar el state"""
        provider_data = cls.PROVIDERS.get(provider)

        if not provider_data:
            raise ValueError("Proveedor OAuth no válido")

        # Validar que el state recibido coincide con el almacenado
        state_stored = request.session.get("oauth_state")
        if state_received != state_stored:
            raise PermissionError("Estado inválido o posible ataque CSRF")

        data = {
            "client_id": provider_data["client_id"],
            "client_secret": provider_data["client_secret"],
            "redirect_uri": provider_data["redirect_uri"],
            "code": code,
            "grant_type": "authorization_code",  # For Google
        }

        response = requests.post(provider_data["token_url"], data=data)

        if response.status_code != 200:
            raise ValueError("Error al obtener el token")

        return response.json()

    @classmethod
    def get_user_info(cls, provider, access_token):
        """Obtiene información del usuario con el access_token"""
        provider_data = cls.PROVIDERS.get(provider)

        if not provider_data:
            raise ValueError("Proveedor OAuth no válido")

        headers = {"Authorization": f"Bearer {access_token}"}
        response = requests.get(provider_data["user_info_url"], headers=headers)

        if response.status_code != 200:
            raise APIException("Error al obtener la información del usuario")

        return response.json()
