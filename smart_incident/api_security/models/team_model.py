from django.db import models
from .user_model import User


class Team(models.Model):
    team_id = models.AutoField(primary_key=True)
    team_name = models.CharField(max_length=255, unique=True)
    team_description = models.CharField(max_length=255)
    team_enable = models.BooleanField(default=True)

    users = models.ManyToManyField(User, through="UserTeam", related_name="teams")

    class Meta:
        db_table = 'security"."team'  # Mantiene la referencia exacta a la tabla
        verbose_name = "Team"
        verbose_name_plural = "Teams"

    def __str__(self):
        return self.team_name
