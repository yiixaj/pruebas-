from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UserManager(BaseUserManager):
    def create_user(self, user_email, password=None, **extra_fields):
        if not user_email:
            raise ValueError('El email es obligatorio')
        user = self.model(user_email=self.normalize_email(
            user_email), **extra_fields)
        user.set_password(password)  # Encripta la contraseña
        user.save(using=self._db)
        return user

    def create_superuser(self, user_email, password=None, **extra_fields):
        # Necesario para permisos de admin
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(user_email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ADMINISTRADOR = 'A'
    OPERADOR = 'O'
    REPORTEADOR = 'R'

    USER_ROLE_CHOICES = [
        (ADMINISTRADOR, 'Administrador'),
        (OPERADOR, 'Operador'),
        (REPORTEADOR, 'Reporteador'),
    ]

    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=255)
    user_lastname = models.CharField(max_length=255)
    user_email = models.EmailField(unique=True)
    user_enable = models.BooleanField(default=True)
    user_phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user_recovery_password_date = models.DateTimeField(blank=True, null=True)
    user_role = models.CharField(
        max_length=1,
        choices=USER_ROLE_CHOICES,
        default=OPERADOR,
    )

    # Recomendado para habilitar/deshabilitar usuarios
    is_active = models.BooleanField(default=True)

    objects = UserManager()

    USERNAME_FIELD = 'user_email'
    REQUIRED_FIELDS = ['user_name', 'user_lastname']

    class Meta:
        db_table = 'security"."user'
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return self.user_email
