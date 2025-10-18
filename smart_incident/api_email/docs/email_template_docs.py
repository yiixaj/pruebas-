from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

email_template_preview_doc = swagger_auto_schema(
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=["email_template_id", "variables"],
        properties={
            "email_template_id": openapi.Schema(
                type=openapi.TYPE_INTEGER,
                description="ID de la plantilla a previsualizar",
                example=1,
            ),
            "variables": openapi.Schema(
                type=openapi.TYPE_OBJECT,
                description="Diccionario con variables dinámicas para renderizar la plantilla",
                properties={
                    "grupo": openapi.Schema(
                        type=openapi.TYPE_STRING, example="VIP"
                    ),
                    "porcentaje": openapi.Schema(
                        type=openapi.TYPE_STRING, example="85%"
                    ),
                    "fecha": openapi.Schema(
                        type=openapi.TYPE_STRING, example="2025-05-22"
                    ),
                    "tipo_tarjeta": openapi.Schema(
                        type=openapi.TYPE_STRING, example="Mastercard"
                    ),
                },
                required=["grupo", "porcentaje", "fecha", "tipo_tarjeta"],
            ),
        },
    ),
    responses={
        200: openapi.Response(
            description="Previsualización del correo con datos renderizados",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "subject": openapi.Schema(
                        type=openapi.TYPE_STRING, description="Asunto renderizado"
                    ),
                    "body": openapi.Schema(
                        type=openapi.TYPE_STRING, description="Cuerpo renderizado"
                    ),
                },
            ),
        ),
        400: "Bad Request",
        404: "Template no encontrado",
    },
    operation_description="Devuelve una previsualización de una plantilla de correo electrónico usando variables de ejemplo",
)
