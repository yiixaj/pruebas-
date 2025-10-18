from rest_framework.views import APIView
from rest_framework.response import Response
from plotly.utils import PlotlyJSONEncoder
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig1  # ruta donde generas fig1
from django.core.cache import cache

class Fig1View(APIView):
    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                'cluster', openapi.IN_QUERY, description="Nombre del cluster",
                type=openapi.TYPE_STRING, required=True
            )
        ]
    )
    def get(self, request):
        cluster = request.GET.get('cluster')
        if not cluster:
            return Response({"error": "El parámetro 'cluster' es obligatorio."}, status=400)
        clave = 'fig01' + cluster
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig1(cluster)
            fig_json = fig.to_plotly_json()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
