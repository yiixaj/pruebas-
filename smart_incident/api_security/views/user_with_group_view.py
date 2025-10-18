from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from api_security.models import Group, UserGroup
from api_security.serializers import (
    UserSerializer,
    GroupSerializer,
    UserWithGroupsRequestSerializer,
    GroupWithViewsResponseSerializer,
)
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from api_configuration.utils.custom_validation_error import CustomValidationError
from api_configuration.utils import ApiBaseAuthenticationMixin


class UserWithGroupsViewSet(ApiBaseAuthenticationMixin, viewsets.ViewSet):

    def get_serializer(self, *args, **kwargs):
        return UserSerializer(*args, **kwargs)

    @swagger_auto_schema(
        request_body=UserWithGroupsRequestSerializer(),
        responses={
            201: openapi.Response(
                "Perfil creado con éxito", GroupWithViewsResponseSerializer
            )
        },
    )
    def create(self, request, *args, **kwargs):
        user_data = request.data.copy()
        group_ids = user_data.pop("group_ids", [])

        user_serializer = self.get_serializer(data=user_data)
        user_serializer.is_valid(raise_exception=True)
        user = user_serializer.save()

        assigned_groups = []

        for group_id in group_ids:
            group = Group.objects.filter(group_id=group_id).first()
            if group:
                if not UserGroup.objects.filter(user=user, group=group).exists():
                    UserGroup.objects.create(user=user, group=group)
                    assigned_groups.append(group)
            else:
                raise CustomValidationError(
                    {"message": f"Perfil con ID {group_id} no encontrado."}
                )

        return Response(
            {
                "user": user_serializer.data,
                "assigned_groups": GroupSerializer(assigned_groups, many=True).data,
            },
            status=status.HTTP_201_CREATED,
        )
