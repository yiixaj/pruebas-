from django.db import models

class EntryMethod(models.Model):
    entry_method_code = models.IntegerField(primary_key=True)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.description

    class Meta:
        db_table = 'security"."entry_method'
        verbose_name = "Entry Method"
        verbose_name_plural = "Entry Methods"