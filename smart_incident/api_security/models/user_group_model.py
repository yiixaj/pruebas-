from django.db import models
from .user_model import User
from .group_model import Group


class UserGroup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)

    class Meta:
        db_table = 'security"."user_group'  # Mantiene la referencia exacta a la tabla
        verbose_name = "UserGroup"
        verbose_name_plural = "UserGroups"
        unique_together = ('user', 'group')
