from django.db import models
from .incident_model import Incident
from .cluster_model import Cluster
from .instrument_type_model import InstrumentType
from .entry_method_model import EntryMethod

class IncidentDetail(models.Model):
    incident_detail_id = models.AutoField(primary_key=True)
    incident = models.ForeignKey(Incident, models.DO_NOTHING, blank=True, null=True)
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    cluster = models.ForeignKey(Cluster, models.DO_NOTHING, blank=True, null=True)
    frequency = models.IntegerField(blank=True, null=True)
    entry_method_code = models.ForeignKey(EntryMethod,on_delete=models.DO_NOTHING,db_column='entry_method_code',blank=True,null=True)
    responder = models.IntegerField(blank=True, null=True)
    response_code = models.CharField(max_length=10, default="")
    iss_response_code = models.CharField(max_length=10, blank=True, null=True)
    acq_response_code = models.CharField(max_length=10, blank=True, null=True)
    instrument_type = models.ForeignKey(InstrumentType,on_delete=models.DO_NOTHING,db_column='instrument_type',blank=True,null=True)
    mti = models.IntegerField(blank=True, null=True)
    internal_rejection_code = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        db_table = (
            'security"."incident_detail'  # Mantiene la referencia exacta a la tabla
        )
        verbose_name = "IncidentDetail"
        verbose_name_plural = "IncidentDetails"
