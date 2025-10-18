from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from ..serializers import NewGroupWithUsersSerializer

filter_user_group_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            "user_id",
            openapi.IN_QUERY,
            description="Filtra por user_id",
            type=openapi.TYPE_INTEGER,
        ),
        openapi.Parameter(
            "group_id",
            openapi.IN_QUERY,
            description="Filtra por group_id",
            type=openapi.TYPE_INTEGER,
        ),
    ]
)

multiple_users_with_group_doc = swagger_auto_schema(
    request_body=NewGroupWithUsersSerializer,
    responses={
        200: openapi.Response(
            "Usarios asignados al grupo exitosamente",
            schema=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    "message": openapi.Schema(type=openapi.TYPE_STRING),
                },
            ),
        )
    },
    operation_description="Asignación de usuarios en un grupo",
)
