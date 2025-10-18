from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from common.cluster_graphs import generar_fig_silhouette
from django.core.cache import cache

class FigSilhouetteView(APIView):
    @swagger_auto_schema(
        operation_summary="Evaluación de número de clusters (K) con índice Silhouette",
        operation_description="Devuelve un gráfico de líneas con el índice Silhouette para diferentes valores de K.",
        responses={200: openapi.Response("JSON del gráfico fig_silhouette.")}
    )
    def get(self, request):
        clave = 'fig16'
        datos = cache.get(clave)
        if datos:
            return Response(datos)
        try:
            fig = generar_fig_silhouette()
            fig_json = fig.to_dict()
            cache.set(clave, fig_json, timeout=3600)
            return Response(fig_json)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
