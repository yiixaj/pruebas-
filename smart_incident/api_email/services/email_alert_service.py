import smtplib
from django.template import Template, Context
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from api_configuration.models.email_model import Email
from api_audit.models.alert_trigger_log import AlertTriggerLog
from api_email.utils.render_template import render_template
from api_configuration.utils.fernet_utils import decrypt_password


def send_alert_email(alert_trigger, dynamic_data):
    try:
        template = alert_trigger.email_template

        subject = render_template(template.subject, dynamic_data)
        body = render_template(template.body, dynamic_data)

        recipients = [
            email.strip()
            for email in alert_trigger.recipient_emails.split(",")
            if email.strip()
        ]

        if not recipients:
            raise Exception("No hay destinatarios válidos en recipient_emails.")

        # Obtener la configuración SMTP activa (por ahora usamos la primera disponible)
        try:
            smtp_config = Email.objects.order_by("email_id").last()
        except Email.DoesNotExist:
            raise Exception("No hay configuración SMTP disponible.")

        if not smtp_config.auth_password.startswith("gAAAA"):
            raise Exception("La contraseña SMTP no está encriptada correctamente.")

        decrypted_password = decrypt_password(smtp_config.auth_password)

        # Estructura de email
        msg = MIMEMultipart()
        msg["From"] = f"{smtp_config.sender_name} <{smtp_config.sender_email}>"
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        if smtp_config.sender_reply_to:
            msg.add_header("Reply-To", smtp_config.sender_reply_to)

        msg.attach(MIMEText(body, "plain"))

        # Configurar conexión SMTP
        if smtp_config.server_security == "SSL":
            server = smtplib.SMTP_SSL(
                smtp_config.server_host,
                smtp_config.server_port,
                timeout=smtp_config.server_timeout,
            )
        else:
            server = smtplib.SMTP(
                smtp_config.server_host,
                smtp_config.server_port,
                timeout=smtp_config.server_timeout,
            )
            if smtp_config.server_security == "TLS":
                server.starttls()

        server.login(smtp_config.auth_username, decrypted_password)
        server.send_message(msg)
        server.quit()

        AlertTriggerLog.objects.create(
            trigger=alert_trigger,
            success=True,
            variables_used=dynamic_data,
        )

    except Exception as e:
        AlertTriggerLog.objects.create(
            trigger=alert_trigger,
            success=False,
            error_message=str(e),
            variables_used=dynamic_data,
        )
        raise
