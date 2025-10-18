from django.db import models


class Group(models.Model):
    group_id = models.AutoField(primary_key=True)
    group_name = models.CharField(max_length=255)
    group_enable = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    not_editable = models.BooleanField(default=False)

    class Meta:
        db_table = 'security"."group'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Group"
        verbose_name_plural = "Groups"

    def __str__(self):
        return self.group_name
