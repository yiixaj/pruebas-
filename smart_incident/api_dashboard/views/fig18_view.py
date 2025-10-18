from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig18
from django.core.cache import cache

class Fig18View(APIView):
    @swagger_auto_schema(
        operation_summary="Tasa de Rechazo (%) por Código Interno",
        operation_description="Devuelve un gráfico de barra que muestra la tasa de rechazo por código interno para un cluster específico.",
        manual_parameters=[
            openapi.Parameter(
                name="cluster",
                in_=openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                required=True,
                description="Número del cluster (por ejemplo: '2', '4', etc.)"
            )
        ],
        responses={200: openapi.Response("JSON del gráfico fig18.")}
    )
    def get(self, request):
        cluster = request.query_params.get("cluster")
        if not cluster:
            return Response({"error": "Debe proporcionar un parámetro 'cluster'"}, status=400)
        clave = 'fig18' + cluster
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig_json = generar_fig18(cluster)
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)