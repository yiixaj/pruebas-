from django.db import models
from api_configuration.utils.fernet_utils import encrypt_password


class Email(models.Model):
    email_id = models.AutoField(primary_key=True)
    server_name = models.CharField(max_length=255)
    server_host = models.CharField(max_length=255)
    server_port = models.IntegerField()
    server_security = models.CharField(
        max_length=10, choices=[("TLS", "TLS"), ("SSL", "SSL"), ("None", "None")]
    )
    server_timeout = models.IntegerField()

    auth_username = models.CharField(max_length=255)
    auth_password = models.CharField(max_length=255)  # Se almacenará encriptado

    sender_email = models.EmailField()
    sender_name = models.CharField(max_length=255)
    sender_reply_to = models.EmailField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'configuration"."email'
        verbose_name = "EmailConfiguration"
        verbose_name_plural = "EmailConfigurations"

    def save(self, *args, **kwargs):
        if self.auth_password and not self.auth_password.startswith("gAAAA"):
            self.auth_password = encrypt_password(self.auth_password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.server_name
