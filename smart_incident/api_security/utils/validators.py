from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import (
    UserAttributeSimilarityValidator,
    CommonPasswordValidator,
    NumericPasswordValidator,
)


# Personalización de CommonPasswordValidator
class CustomCommonPasswordValidator(CommonPasswordValidator):
    def __init__(self, *args, **kwargs):
        message = kwargs.pop("message", None)  # Quitamos el mensaje de kwargs
        super().__init__(*args, **kwargs)
        self.custom_message = message

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError as e:
            # Personalizar el mensaje de error
            if self.custom_message:
                raise ValidationError(self.custom_message)
            raise e


# Personalización de NumericPasswordValidator
class CustomNumericPasswordValidator(NumericPasswordValidator):
    def __init__(self, *args, **kwargs):
        message = kwargs.pop("message", None)  # Quitamos el mensaje de kwargs
        super().__init__(*args, **kwargs)
        self.custom_message = message

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError as e:
            # Personalizar el mensaje de error
            if self.custom_message:
                raise ValidationError(self.custom_message)
            raise e
