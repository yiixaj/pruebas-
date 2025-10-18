from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig7
from django.core.cache import cache


class Fig7View(APIView):
    @swagger_auto_schema(
        operation_description="Genera gráfico fig7: Número de transacciones por cluster, destacando los que superan el umbral.",
        manual_parameters=[
            openapi.Parameter(
                'umbral',
                openapi.IN_QUERY,
                description="Umbral de transacciones para resaltar clusters (ej. 100000)",
                type=openapi.TYPE_INTEGER,
                required=True
            )
        ],
        responses={
            200: openapi.Response(
                description="Gráfico en formato JSON compatible con Plotly",
                examples={
                    "application/json": {
                        "data": [{"type": "bar", "x": ["Cluster A"], "y": [10000]}],
                        "layout": {"title": "Número de transacciones por cluster"}
                    }
                }
            ),
            400: "Parámetro 'umbral' faltante o inválido",
            500: "Error interno del servidor"
        }
    )
    def get(self, request):
        umbral = request.query_params.get("umbral")
        if umbral is None:
            return Response({"error": "Debe proporcionar un parámetro 'umbral'"}, status=400)
        clave = 'fig07'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            umbral = int(umbral)
            fig = generar_fig7(umbral)
            fig_json = fig.to_plotly_json()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except ValueError:
            return Response({"error": "'umbral' debe ser un número entero"}, status=400)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
