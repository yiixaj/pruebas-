from django.db import models
from .group_model import Group
from .view_model import View


class GroupView(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    view = models.ForeignKey(View, on_delete=models.CASCADE)

    class Meta:
        db_table = 'security"."group_view'  # Mantiene la referencia exacta a la tabla
        verbose_name = "GroupView"
        verbose_name_plural = "GroupViews"
        unique_together = ('group', 'view')
