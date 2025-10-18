from django.db import models
from .user_model import User
from .team_model import Team


class UserTeam(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        db_table = 'security"."user_team'  # Mantiene la referencia exacta a la tabla
        verbose_name = "UserTeam"
        verbose_name_plural = "UserTeams"
        unique_together = ("user", "team")
