from rest_framework import serializers
from api_security.models import View, Group, GroupView
from api_configuration.utils.custom_validation_error import CustomValidationError

class GroupViewSerializer(serializers.ModelSerializer):
    group = serializers.PrimaryKeyRelatedField(
        queryset=Group.objects.all())
    view = serializers.PrimaryKeyRelatedField(queryset=View.objects.all())

    class Meta:
        model = GroupView
        fields = ('__all__')

    def validate(self, data):
        if GroupView.objects.filter(group=data['group'], view=data['view']).exists():
            raise CustomValidationError(
                {"message": "Este grupo ya tiene la vista asignada."})
        return data
