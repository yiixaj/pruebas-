from django.db import models


class View(models.Model):
    view_id = models.AutoField(primary_key=True)
    view_type = models.IntegerField()
    view_name = models.CharField(max_length=255)
    view_description = models.CharField(max_length=255)
    view_enable = models.BooleanField(default=True)

    class Meta:
        db_table = 'security"."view'  # Mantiene la referencia exacta a la tabla
        verbose_name = "View"
        verbose_name_plural = "Views"

    def __str__(self):
        return self.view_name
