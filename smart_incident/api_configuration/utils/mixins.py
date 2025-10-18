from api_authentication.permissions import CustomRolePermission
from rest_framework_simplejwt.authentication import JWTAuthentication


class ApiBaseAuthenticationMixin:
    """
    Este mixin maneja la autenticación básica y el JWT.
    """

    permission_classes = (CustomRolePermission,)
    authentication_classes = (JWTAuthentication,)
