from rest_framework import status
from rest_framework.exceptions import APIException
from django.utils.translation import gettext_lazy as _


class CustomValidationError(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = _("Entrada no válida.")
    default_code = "invalid"

    def __init__(self, detail=None, status_code=None, params=None):

        if detail is None:
            detail = self.default_detail
        if status_code is None:
            status_code = self.status_code

        # Si `params` es proporcionado, intenta formatear `detail`
        if params:
            if isinstance(detail, str):
                detail = detail % params
            elif isinstance(detail, list):
                detail = [item % params if isinstance(
                    item, str) else item for item in detail]
            elif isinstance(detail, dict):
                detail = {key: value % params if isinstance(
                    value, str) else value for key, value in detail.items()}

        # Manejo de múltiples errores en listas
        if isinstance(detail, str):
            detail = [detail]
        elif isinstance(detail, CustomValidationError):
            detail = detail.detail
        elif isinstance(detail, (list, tuple)):
            final_detail = []
            for item in detail:
                if isinstance(item, CustomValidationError):
                    final_detail.extend(item.detail)
                else:
                    final_detail.append(item)
            detail = final_detail

        self.detail = detail
        self.status_code = status_code
