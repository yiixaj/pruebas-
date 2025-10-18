from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig_area_monto
from django.core.cache import cache

class FigAreaMontoView(APIView):
    @swagger_auto_schema(
        operation_summary="Distribución porcentual de montos por hora",
        operation_description="Devuelve un gráfico de área que muestra la distribución porcentual de montos por hora agrupado por cluster.",
        responses={200: openapi.Response("JSON del gráfico fig_area_monto.")}
    )
    def get(self, request):
        clave = 'fig14'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig_area_monto()
            fig_json = fig.to_dict()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
