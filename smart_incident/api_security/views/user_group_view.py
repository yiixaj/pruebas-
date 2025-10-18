from rest_framework import viewsets
from rest_framework import status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from api_security.models import UserGroup
from api_security.serializers import UserGroupSerializer, NewGroupWithUsersSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)
from ..docs import filter_user_group_doc, multiple_users_with_group_doc
from rest_framework.decorators import action
from ..filters import UserGroupFilter


class UserGroupViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = UserGroup.objects.all()
    serializer_class = UserGroupSerializer
    pagination_class = CustomPageNumberPagination
    filter_backends = [DjangoFilterBackend]
    filterset_class = UserGroupFilter
    
    @filter_user_group_doc
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @multiple_users_with_group_doc
    @action(detail=False, methods=["post"], url_path="multiple-users")
    def multiple_users(self, request):
        """Lógica personalizada para actualizar varios usuarios en un grupo"""
        serializer = NewGroupWithUsersSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        group = serializer.validated_data["group_id"]
        users = serializer.validated_data["user_ids"]

        # Nuevos usuarios al grupo
        new_users = {user.user_id for user in users}

        # Usuarios actuales del grupo
        current_users = set(
            UserGroup.objects.filter(group=group).values_list("user_id", flat=True)
        )

        # Separar por usuarios a agregar y eliminar
        users_to_add = new_users - current_users
        users_to_remove = current_users - new_users

        # Agregar nuevos usuarios
        user_groups = [
            UserGroup(user_id=user_id, group=group) for user_id in users_to_add
        ]
        UserGroup.objects.bulk_create(user_groups)

        # Eliminar usuarios que ya no deben estar en el grupo
        UserGroup.objects.filter(group=group, user_id__in=users_to_remove).delete()

        return Response(
            {"message": "Usuarios asignados correctamente al grupo"},
            status=status.HTTP_200_OK,
        )
