from rest_framework import serializers
from api_security.models import User, Group, UserGroup
from api_configuration.utils.custom_validation_error import CustomValidationError


class UserGroupSerializer(serializers.Serializer):
    group_id = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    class Meta:
        model = UserGroup
        fields = "__all__"


class NewGroupWithUsersSerializer(serializers.Serializer):
    group_id = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())
    user_ids = serializers.ListField(
        child=serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    )

    def validate_group_id(self, obj):
        """Validar si el grupo existe"""
        if not Group.objects.filter(group_id=obj.group_id).exists():
            raise serializers.ValidationError(
                f"El grupo con el ID {obj.group_id} proporcionado no existe"
            )
        return obj

    def validate_users(self, objs):
        """Validar si todos los usuarios existen"""
        for obj in objs:
            if not User.objects.filter(user_id=obj.user_id).exists():
                raise serializers.ValidationError(
                    f"El usuario con el ID {obj.user_id} no existe"
                )
        return objs
