from rest_framework import viewsets, status
from rest_framework.response import Response
from api_security.models import GroupView, View
from api_security.serializers import (
    GroupSerializer,
    ViewSerializer,
    GroupWithViewsRequestSerializer,
    GroupWithViewsResponseSerializer,
)
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from api_configuration.utils.custom_validation_error import CustomValidationError
from api_configuration.utils import ApiBaseAuthenticationMixin


class GroupWithViewViewSet(ApiBaseAuthenticationMixin, viewsets.ViewSet):

    def get_serializer(self, *args, **kwargs):
        return GroupSerializer(*args, **kwargs)

    @swagger_auto_schema(
        request_body=GroupWithViewsRequestSerializer,
        responses={
            201: openapi.Response(
                "Perfil creado con éxito", GroupWithViewsResponseSerializer
            )
        },
    )
    def create(self, request, *args, **kwargs):
        group_data = request.data.copy()
        view_ids = group_data.pop("view_ids", [])

        group_serializer = self.get_serializer(data=group_data)
        group_serializer.is_valid(raise_exception=True)
        group = group_serializer.save()

        assigned_views = []

        for view_id in view_ids:
            view = View.objects.filter(view_id=view_id).first()
            if view:
                if not GroupView.objects.filter(group=group, view=view).exists():
                    GroupView.objects.create(group=group, view=view)
                    assigned_views.append(view)
            else:
                raise CustomValidationError(
                    {"message": f"Vista con ID {view_id} no encontrada."}
                )

        return Response(
            {
                "group": group_serializer.data,
                "assigned_views": ViewSerializer(assigned_views, many=True).data,
            },
            status=status.HTTP_201_CREATED,
        )
