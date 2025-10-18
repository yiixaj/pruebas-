from django.db import models

# Create your models here.


class Logger(models.Model):
    logger_id = models.AutoField(primary_key=True)
    message = models.CharField(max_length=255)
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    tablename = models.CharField(max_length=255)
    reference_id = models.IntegerField()

    class Meta:
        db_table = 'audit"."logger'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Logger"
        verbose_name_plural = "Loggers"

    def __str__(self):
        return self.message
