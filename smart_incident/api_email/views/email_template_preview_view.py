from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from api_email.models import EmailTemplate
from api_email.serializers.email_template_preview_serializer import (
    EmailTemplatePreviewSerializer,
)
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
)
from api_email.utils.render_template import render_template
from api_email.docs import email_template_preview_doc


class EmailTemplatePreviewView(ApiBaseAuthenticationMixin, APIView):

    @email_template_preview_doc
    def post(self, request):
        serializer = EmailTemplatePreviewSerializer(data=request.data)
        if serializer.is_valid():
            email_template_id = serializer.validated_data["email_template_id"]
            variables = serializer.validated_data["variables"]

            template = get_object_or_404(
                EmailTemplate, email_template_id=email_template_id
            )

            rendered_subject = render_template(template.subject, variables)
            rendered_body = render_template(template.body, variables)

            return Response(
                {"subject": rendered_subject, "body": rendered_body},
                status=status.HTTP_200_OK,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
