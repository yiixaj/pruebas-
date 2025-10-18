from django.db import models

class InstrumentType(models.Model):
    instrument_type_id = models.CharField(max_length=2,primary_key=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.description
    
    class Meta:
        db_table = 'security"."instrument_type'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Instrument Type"
        verbose_name_plural = "Instrument Types" 