from rest_framework import serializers


class EmailTemplatePreviewSerializer(serializers.Serializer):
    email_template_id = serializers.IntegerField()
    variables = serializers.DictField(child=serializers.CharField())
