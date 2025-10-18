from django.db import models

class EmailTemplate(models.Model):
    email_template_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    subject = models.CharField(max_length=255)
    body = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'email"."email_template'
        verbose_name = "EmailTemplate"
        verbose_name_plural = "EmailTemplates"

    def __str__(self):
        return self.name