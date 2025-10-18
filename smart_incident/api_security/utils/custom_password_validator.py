import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class CustomPasswordValidator:
    """ Validador de contraseña personalizado para cumplir con los requisitos de seguridad.
    - Al menos 12 caracteres
    - Al menos una letra mayúscula
    - Al menos una letra minúscula
    - Al menos un número
    - Al menos un carácter especial (*, @, #, $, &, etc.)
    """

    def validate(self, password, user=None):
        errors = []

        if len(password) < 12:
            errors.append(_("La contraseña debe tener al menos 12 caracteres."))

        if not re.search(r'[A-Z]', password):
            errors.append(_("La contraseña debe contener al menos una letra mayúscula."))

        if not re.search(r'[a-z]', password):
            errors.append(_("La contraseña debe contener al menos una letra minúscula."))

        if not re.search(r'\d', password):
            errors.append(_("La contraseña debe contener al menos un número."))

        if not re.search(r'[*@#$&]', password):
            errors.append(_("La contraseña debe contener al menos un carácter especial (*, @, #, $, &)."))

        if len(errors) > 0:
            raise ValidationError(errors)

    def get_help_text(self):
        return _("Tu contraseña debe tener al menos 12 caracteres, una mayúscula, una minúscula, un número y un carácter especial.")
