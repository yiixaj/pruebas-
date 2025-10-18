from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

filter_incident_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            "cluster",
            openapi.IN_QUERY,
            description="Filtra por número de cluster (Ej: 1, 2)",
            type=openapi.TYPE_NUMBER,
            enum=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        ),
        openapi.Parameter(
            "incident_type",
            openapi.IN_QUERY,
            description="Filtra por tipo de incidente (Ej: TI, CL)",
            type=openapi.TYPE_STRING,
            enum=["TI", "CL"]
        ),
        openapi.Parameter(
            "severity",
            openapi.IN_QUERY,
            description="Filtra por severidad (Ej: L, M, H, C)",
            type=openapi.TYPE_STRING,
            enum=["L", "M", "H", "C"]
        ),
    ]
)

filter_incident_detail_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            "incident_id",
            openapi.IN_QUERY,
            description="Filtra por incident_id",
            type=openapi.TYPE_INTEGER,
        ),
    ]
)

filter_incident_log_doc = swagger_auto_schema(
    manual_parameters=[
        openapi.Parameter(
            "incident_id",
            openapi.IN_QUERY,
            description="Filtra por incident_id",
            type=openapi.TYPE_INTEGER,
        ),
    ]
)
