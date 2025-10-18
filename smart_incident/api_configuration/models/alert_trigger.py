from django.db import models
from api_security.models.team_model import Team
from api_security.models.instrument_type_model import InstrumentType
from api_security.models.cluster_model import Cluster
from api_email.models.email_template_model import EmailTemplate


class AlertTrigger(models.Model):
    TIME_DAYS = "DY"
    TIME_WEEKS = "WK"
    TIME_MONTHS = "MT"

    TIME_UNIT_CHOICES = [
        (TIME_DAYS, "Días"),
        (TIME_WEEKS, "Semanas"),
        (TIME_MONTHS, "Meses"),
    ]

    THRESHOLD_PERCENTAGE = "PR"
    THRESHOLD_ABSOLUTE = "AB"

    THRESHOLD_TYPE_CHOICES = [
        (THRESHOLD_PERCENTAGE, "Porcentaje"),
        (THRESHOLD_ABSOLUTE, "Número absoluto"),
    ]

    alert_trigger_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    # Filtros del trigger
    assigned_to_team = models.ForeignKey(
        Team, on_delete=models.DO_NOTHING, null=True, blank=True
    )
    cluster = models.ForeignKey(
        Cluster, models.DO_NOTHING, blank=True, null=True
    )
    response_code = models.CharField(max_length=10, blank=True, default="")
    internal_rejection_code = models.CharField(max_length=10, null=True, blank=True)
    instrument_type = models.ForeignKey(
        InstrumentType, on_delete=models.DO_NOTHING, null=True, blank=True
    )

    # Rango de tiempo
    time_range_value = models.PositiveIntegerField(default=7)
    time_range_unit = models.CharField(max_length=10, choices=TIME_UNIT_CHOICES)

    # Condición del trigger
    threshold_value = models.FloatField()
    threshold_type = models.CharField(max_length=20, choices=THRESHOLD_TYPE_CHOICES)

    # Asociación de plantilla
    email_template = models.ForeignKey(
        EmailTemplate, on_delete=models.DO_NOTHING, related_name="alert_triggers"
    )
    recipient_emails = models.TextField(help_text="Lista separada por coma")
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'configuration"."alert_trigger'
        verbose_name = "AlertTrigger"
        verbose_name_plural = "AlertTriggers"

    def __str__(self):
        return self.name
