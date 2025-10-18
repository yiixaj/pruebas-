from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from ..serializers import NewTeamSerializer

new_team_with_group_doc = swagger_auto_schema(
    request_body=NewTeamSerializer,
    responses={
        200: openapi.Response(
            "Equipo creado exitosamente",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "message": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
        )
    },
    operation_description="Creación de equipo con asignación de usuarios",
)

update_team_with_group_doc = swagger_auto_schema(
    request_body=NewTeamSerializer,
    responses={
        200: openapi.Response(
            "Equipo actualizado exitosamente",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "message": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
        )
    },
    operation_description="Actualización de equipo con asignación de usuarios",
)
