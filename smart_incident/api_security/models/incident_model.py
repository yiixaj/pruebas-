from django.db import models
from .team_model import Team
from .business_unit_model import BusinessUnit
from .cluster_model import Cluster

class Incident(models.Model):
    NEW = "NW"
    IN_PROGRESS = "PR"
    RESOLVED = "RS"

    STATUS_CHOICES = [
        (NEW, "Nuevo"),
        (IN_PROGRESS, "En proceso"),
        (RESOLVED, "Resuelto"),
    ]

    TRANSACTIONS_INCLUDED = "TI"
    CLASSIFICATION = "CL"

    INCIDENT_TYPE_CHOICES = [
        (TRANSACTIONS_INCLUDED, "Transacciones Incluidas"),
        (CLASSIFICATION, "Clasificación"),
    ]

    LOW = "L"
    MEDIUM = "M"
    HIGH = "H"
    CRITICAL = "C"

    SEVERITY_CHOICES = [
        (LOW, "Low"),
        (MEDIUM, "Medium"),
        (HIGH, "High"),
        (CRITICAL, "Critical"),
    ]

    incident_id = models.AutoField(primary_key=True)
    cluster = models.ForeignKey(Cluster, models.DO_NOTHING, blank=True, null=True)
    status = models.CharField(max_length=2, choices=STATUS_CHOICES, default=NEW)
    response_code = models.CharField(max_length=10, default="")
    internal_rejection_code = models.CharField(max_length=10, default="")
    cause = models.TextField(blank=True, null=True)
    proposed_solution = models.TextField(blank=True, null=True)
    total_rejections = models.IntegerField(default=0)
    amount_ars = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    amount_usd = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    cluster_rejection_rate = models.FloatField(default=0)
    global_rejection_rate = models.FloatField(default=0)


    error_code = models.CharField(max_length=50)
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    assigned_to = models.ForeignKey(Team, models.DO_NOTHING, blank=True, null=True)
    business_unit = models.ForeignKey(
        BusinessUnit, models.DO_NOTHING, blank=True, null=True
    )
    incident_type = models.CharField(
        max_length=2, choices=INCIDENT_TYPE_CHOICES, default=TRANSACTIONS_INCLUDED
    )
    severity = models.CharField(max_length=1, choices=SEVERITY_CHOICES, default=LOW)

    class Meta:
        db_table = 'security"."incident'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Incident"
        verbose_name_plural = "Incidents"

    def __str__(self):
        return self.error_code
