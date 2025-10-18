from django.db import models

class Cluster(models.Model):
    cluster_id = models.AutoField(primary_key=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.description
    
    class Meta:
        db_table = 'security"."cluster'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Cluster"
        verbose_name_plural = "Clusters"