
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig8
from django.core.cache import cache

class Fig8View(APIView):
    @swagger_auto_schema(
        operation_description="Genera gráfico fig8: Top 10 establecimientos con más rechazos erróneos",
        responses={
            200: openapi.Response(
                description="Gráfico en formato JSON compatible con Plotly",
                examples={
                    "application/json": {
                        "data": [{"type": "bar", "x": ["A", "B"], "y": [40, 60]}],
                        "layout": {"title": "Top errores por establecimiento"}
                    }
                }
            ),
            500: "Error interno del servidor"
        }
    )
    def get(self, request):
        clave = 'fig08'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig8()
            fig_json = fig.to_plotly_json()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
