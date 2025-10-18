from django.utils import timezone
from django.contrib.auth.hashers import make_password
from rest_framework_simplejwt.tokens import RefreshToken
from api_security.models import User


class UserService:
    """Manejo de usuarios para la autenticación OAuth"""

    @staticmethod
    def get_or_create_user_oauth(user_info):
        """Busca o crea un usuario con los datos de OAuth"""
        user, _ = User.objects.get_or_create(
            user_email=user_info["email"],
            defaults={
                "user_name": user_info["name"].split()[0],
                "user_lastname": " ".join(user_info["name"].split()[1:]),
                "user_role": User.OPERADOR,  # Ajustar el rol que tendrá el usuario
                "password": make_password(None),
            },
        )

        # Actualizar 'last_login'
        user.last_login = timezone.now()
        user.save()

        return user
