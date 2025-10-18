from django.db import models


class BusinessUnit(models.Model):
    business_unit_id = models.AutoField(primary_key=True)
    business_unit_name = models.CharField(max_length=255)
    business_unit_description = models.CharField(max_length=255)
    business_unit_enable = models.BooleanField(default=True)

    class Meta:
        db_table = 'security"."business_unit'  # Mantiene la referencia exacta a la tabla
        verbose_name = "BusinessUnit"
        verbose_name_plural = "BusinessUnits"

    def __str__(self):
        return self.business_unit_name
