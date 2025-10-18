from rest_framework.views import APIView
from rest_framework.response import Response
from plotly.utils import PlotlyJSONEncoder
import json
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig_area_trans
from django.core.cache import cache

class FigAreaTransView(APIView):
    @swagger_auto_schema(
        operation_description="Distribución porcentual de transacciones por hora (por cluster).",
        responses={
            200: openapi.Response(
                description="Gráfico en formato JSON compatible con Plotly",
                examples={
                    "application/json": {
                        "data": [{"type": "scatter", "x": ["08:00", "09:00"], "y": [5.2, 6.1]}],
                        "layout": {"title": "Distribución porcentual de transacciones por hora"}
                    }
                }
            )
        }
    )
    def get(self, request):
        clave = 'fig15'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig_area_trans()
            fig_json = fig.to_plotly_json()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
