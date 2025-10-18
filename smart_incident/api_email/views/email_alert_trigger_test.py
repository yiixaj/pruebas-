from rest_framework.views import APIView
from rest_framework.response import Response
from api_configuration.models import AlertTrigger
# from api_email.services.email_alert_service import send_alert_email
from api_email.tasks.email_alert_task import send_alert_email_task
from api_configuration.utils import (
    ApiBaseAuthenticationMixin,
)
from api_email.utils.render_template import render_template


class EmailSimulateAlertTriggerTestView(ApiBaseAuthenticationMixin, APIView):
    def post(self, request, pk):
        try:
            trigger = AlertTrigger.objects.get(alert_trigger_id=pk)
        except AlertTrigger.DoesNotExist:
            return Response({"error": "Trigger no encontrado."}, status=404)

        # Datos de prueba para reemplazar {{variables}}
        
        try:
            # send_alert_email(trigger, dynamic_data)
            send_alert_email_task.delay(trigger.alert_trigger_id)
            return Response({"message": "Correo enviado correctamente"})
            # subject = render_template(trigger.email_template.subject, dynamic_data)
            # body = render_template(trigger.email_template.body, dynamic_data)

            # recipients = [
            #     email.strip()
            #     for email in trigger.recipient_emails.split(",")
            #     if email.strip()
            # ]

            # return Response(
            #     {"subject": subject, "body": body, "recipients": recipients}
            # )
        except Exception as e:
            return Response({"error": str(e)}, status=500)
