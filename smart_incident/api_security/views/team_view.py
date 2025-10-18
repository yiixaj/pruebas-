from rest_framework import viewsets, permissions
from api_security.models import Team, UserTeam
from rest_framework import status
from rest_framework.response import Response
from api_security.serializers import TeamSerializer, NewTeamSerializer
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
    CustomPageNumberPagination,
)
from ..docs import new_team_with_group_doc, update_team_with_group_doc


class TeamViewSet(ApiBaseAuthenticationMixin, viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    pagination_class = CustomPageNumberPagination

    @new_team_with_group_doc
    def create(self, request, *args, **kwargs):
        # Validación de campos
        serializer = NewTeamSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Extraer 'user_ids y eliminarlo de los datos válidos
        users = serializer.validated_data.pop("user_ids", [])
        user_ids = {user.user_id for user in users}

        # Crear el equipo solo con los datos válidos
        team = Team.objects.create(**serializer.validated_data)

        # Agregar nuevos usuarios si existen
        if user_ids:
            user_teams = [UserTeam(user_id=user_id, team=team) for user_id in user_ids]
            UserTeam.objects.bulk_create(user_teams)

        response_serializer = TeamSerializer(team)

        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    @update_team_with_group_doc
    def partial_update(self, request, *args, **kwargs):
        kwargs["partial"] = True
        partial = kwargs.pop("partial", False)
        team = self.get_object()

        # Serializar los datos con validación parcial
        serializer = NewTeamSerializer(
            instance=team, data=request.data, partial=partial
        )
        serializer.is_valid(raise_exception=True)

        # Usuarios actuales del equipo
        users = serializer.validated_data.pop("user_ids", None)

        # Actualizar datos del equipo
        serializer.save()

        if users is not None:
            new_users = {user.user_id for user in users}
            current_users = set(
                UserTeam.objects.filter(team=team).values_list("user_id", flat=True)
            )

            # Separar por usuarios a agregar y eliminar
            users_to_add = new_users - current_users
            users_to_remove = current_users - new_users

            # Agregar nuevos usuarios al equipo
            user_teams = [
                UserTeam(user_id=user_id, team=team) for user_id in users_to_add
            ]
            UserTeam.objects.bulk_create(user_teams)

            # Eliminar usuarios que ya no deben estar en el equipo
            UserTeam.objects.filter(team=team, user_id__in=users_to_remove).delete()

        response_serializer = TeamSerializer(team)

        return Response(response_serializer.data, status=status.HTTP_200_OK)
