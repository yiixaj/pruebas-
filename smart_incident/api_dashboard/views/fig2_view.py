from rest_framework.views import APIView
from rest_framework.response import Response
from plotly.utils import PlotlyJSONEncoder
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig2  # Ajusta la ruta según tu estructura
from django.core.cache import cache

class Fig2View(APIView):
    @swagger_auto_schema(
        operation_description="Genera gráfico fig2: Top 6 establecimientos (porcentaje respecto al total)",
        manual_parameters=[
            openapi.Parameter(
                'cluster',
                openapi.IN_QUERY,
                description="Número del cluster (por ejemplo: '2', '4', etc.)",
                type=openapi.TYPE_STRING,
                required=True
            )
        ],
        responses={
            200: openapi.Response(
                description="Gráfico en formato JSON compatible con Plotly",
                examples={
                    "application/json": {
                        "data": [{"type": "bar", "x": ["A", "B"], "y": [10, 20]}],
                        "layout": {"title": "Top establecimientos"}
                    }
                }
            ),
            400: "Parámetro 'cluster' faltante",
            500: "Error interno del servidor"
        }
    )
    def get(self, request):
        cluster = request.query_params.get("cluster")
        if not cluster:
            return Response({"error": "Debe proporcionar un parámetro 'cluster'"}, status=400)
        # clave = 'fig02' + cluster
        # datos = cache.get(clave)
        # if datos:
        #     return Response(datos)
        try:
            fig = generar_fig2(cluster)
            fig_json = fig.to_plotly_json()
            # cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)