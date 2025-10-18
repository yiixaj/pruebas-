from rest_framework import serializers
from api_security.models import User


class UserSerializer(serializers.ModelSerializer):
    user_role_label = serializers.CharField(
        source="get_user_role_display", read_only=True
    )

    class Meta:
        model = User
        fields = [
            "user_id",
            "user_name",
            "user_lastname",
            "user_email",
            "user_role",
            "user_role_label",
        ]
        ref_name = "UserAuth"
