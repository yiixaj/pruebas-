from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from ..serializers import OAuthCallbackSerializer, login_response_schema

oauth_login_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            name="provider",
            in_=openapi.IN_PATH,
            description="Proveedor de OAuth",
            type=openapi.TYPE_STRING,
            # enum=["google", "facebook", "entra_id"],
            enum=["google", "facebook"],
            required=True,
        )
    ],
    responses={
        200: openapi.Response(
            description="URL de autenticación",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "auth_url": openapi.Schema(
                        type=openapi.TYPE_STRING,
                        format=openapi.FORMAT_URI,
                        description="URL de autenticación para OAuth",
                    )
                },
            ),
        )
    },
    operation_description="Redirige al proveedor OAuth para autenticación",
)

oauth_callback_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            name="provider",
            in_=openapi.IN_PATH,
            description="Proveedor de OAuth",
            type=openapi.TYPE_STRING,
            # enum=["google", "facebook", "entra_id"],
            enum=["google", "facebook"],
            required=True,
        ),
        openapi.Parameter(
            name="code",
            in_=openapi.IN_QUERY,
            description="Código de autorización recibido del proveedor OAuth",
            type=openapi.TYPE_STRING,
            required=True,
        ),
        openapi.Parameter(
            name="state",
            in_=openapi.IN_QUERY,
            description="Estado recibido en la redirección OAuth",
            type=openapi.TYPE_STRING,
            required=True,
        ),
    ],
    responses={
        200: openapi.Response(description="Login exitoso", schema=login_response_schema)
    },
    operation_description="Autenticación de usuario con su respectivo proveedor",
)
