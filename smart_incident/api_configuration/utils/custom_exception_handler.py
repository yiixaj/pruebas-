import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):

    # Llama al manejador de excepciones de DRF
    response = exception_handler(exc, context)

    # Registra la excepción en los logs
    logger.error(f"Error: {exc} | Contexto: {context}", exc_info=True)

    # Si DRF maneja la excepción, personalizamos la estructura del JSON de respuesta
    if response is not None:

        response.data = {
            "status": "error",
            "message": "Ocurrió un error en la solicitud.",
            "details": {
                "error": response.data,
                "context": {
                    "view": str(context.get("view")),
                    "request": str(context.get("request"))
                }
            }
        }
        return response

    # Si la excepción no fue manejada por DRF, la procesamos manualmente
    message = getattr(exc, "message", "Ocurrió un error en el servidor.")
    status_code = getattr(exc, "status_code",
                          status.HTTP_500_INTERNAL_SERVER_ERROR)

    response_data = {
        "status": "error",
        "message": message,
        "details": {
            "error": str(exc),
            "context": {
                "view": str(context.get("view")),
                "request": str(context.get("request"))
            }
        }
    }

    return Response(response_data, status=status_code)
