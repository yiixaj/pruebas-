from django.db import models
from django.contrib.auth import get_user_model
from .incident_model import Incident

User = get_user_model()

class IncidentLog(models.Model):
    incident_log_id = models.AutoField(primary_key=True)
    incident = models.ForeignKey(Incident, on_delete=models.CASCADE, related_name="logs")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'security"."incident_log'
        ordering = ['-created_at']
        verbose_name = "Incident Log"
        verbose_name_plural = "Incident Logs"    