from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig9
from django.core.cache import cache

class Fig9View(APIView):
    @swagger_auto_schema(
        operation_summary="Distribución del monto autorizado por cluster",
        operation_description="Genera un gráfico de caja (boxplot) mostrando la distribución de los montos autorizados por cluster.",
        responses={200: openapi.Response("JSON del gráfico fig9.")}
    )
    def get(self, request):
        clave = 'fig09'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        fig = generar_fig9()
        fig_json = fig.to_dict()
        cache.set(clave, fig_json, timeout=3600)
        return Response(fig_json)
