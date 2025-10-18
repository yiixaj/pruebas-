from django.db import models
from api_configuration.models.alert_trigger import AlertTrigger


class AlertTriggerLog(models.Model):
    log_id = models.AutoField(primary_key=True)
    trigger = models.ForeignKey(
        AlertTrigger, on_delete=models.CASCADE, related_name="logs"
    )
    executed_at = models.DateTimeField(auto_now_add=True)
    success = models.BooleanField(default=True)
    error_message = models.TextField(null=True, blank=True)
    variables_used = models.JSONField(null=True, blank=True)

    class Meta:
        db_table = 'audit"."alert_trigger_log'
        verbose_name = "AlertTriggerLog"
        verbose_name_plural = "AlertTriggerLogs"

    def __str__(self):
        return f"{self.trigger.name} - {self.executed_at}"
