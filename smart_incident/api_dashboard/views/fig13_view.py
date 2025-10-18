from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig13
from django.core.cache import cache

class Fig13View(APIView):
    @swagger_auto_schema(
        operation_summary="Distribución horaria de montos",
        operation_description="Devuelve un gráfico de línea que muestra la distribución horaria de montos autorizados para un cluster específico.",
        manual_parameters=[
            openapi.Parameter(
                name="cluster",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                required=True,
                description="Número del cluster (por ejemplo: '2', '4', etc.)"
            )
        ],
        responses={200: openapi.Response("JSON del gráfico fig13.")}
    )
    def get(self, request):
        cluster = request.query_params.get("cluster")
        if not cluster:
            return Response({"error": "Debe proporcionar un parámetro 'cluster'"}, status=400)
        clave = 'fig13' + cluster
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig13(cluster)
            fig_json = fig.to_dict()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
