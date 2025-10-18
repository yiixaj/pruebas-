from rest_framework import serializers
from api_security.models import User, Team
from api_authentication.serializers import UserSerializer


class GeneralTeamSerializer(serializers.ModelSerializer):

    class Meta:
        model = Team
        fields = "__all__"


class TeamSerializer(serializers.ModelSerializer):
    users = UserSerializer(many=True, read_only=True)

    class Meta:
        model = Team
        fields = "__all__"


class NewTeamSerializer(serializers.ModelSerializer):
    user_ids = serializers.ListField(
        child=serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    )

    class Meta:
        model = Team
        fields = "__all__"

    def validate_user_ids(self, objs):
        """Validar si todos los usuarios existen"""
        for obj in objs:
            if not User.objects.filter(user_id=obj.user_id).exists():
                raise serializers.ValidationError(
                    f"El usuario con el ID {obj.user_id} no existe"
                )
        return objs
