from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
import math


class CustomPageNumberPagination(PageNumberPagination):
    page_size = 25  # Tamaño por defecto
    # Permite modificar el tamaño de página con ?page_size=
    page_size_query_param = 'page_size'
    max_page_size = 100  # Límite máximo de elementos por página

    def get_paginated_response(self, data):
        # Calcula el total de páginas
        total_pages = math.ceil(self.page.paginator.count /
                                self.get_page_size(self.request))
        return Response({
            "total_items": self.page.paginator.count,  # Total de registros
            # Tamaño de página actual
            "page_size": self.get_page_size(self.request),
            "current_page": self.page.number,  # Página actual
            "total_pages": total_pages,  # Número total de páginas
            "next": self.get_next_link(),  # Enlace a la siguiente página
            "previous": self.get_previous_link(),  # Enlace a la anterior página
            "results": data,  # Datos paginados
        })
