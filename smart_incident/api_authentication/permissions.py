from rest_framework.permissions import BasePermission, SAFE_METHODS


class CustomRolePermission(BasePermission):
    """
    Define permisos basados en el rol del usuario
    - 'A' (Admin) -> Tiene acceso total (CRUD en todos los endpoints)
    - 'O' (Operador) -> CRUD en 'incident' e 'incident_detail', lectura en los demás
    - 'R' (Reporteador) -> Solo lectura en todos los endpoints
    """

    # Rutas públicas que no requieren autenticación
    PUBLIC_ENDPOINTS = [
        "auth/v1/login",
        "auth/v1/oauth",
        "auth/v1/token/refresh",
    ]

    def has_permission(self, request, view):
        user = request.user

        if any(endpoint in request.path for endpoint in self.PUBLIC_ENDPOINTS):
            return True

        # Si el usuario no está autenticado, se deniega el acceso
        if not user or not user.is_authenticated:
            return False

        # Admin (A) -> Acceso completo a todos los endpoints
        if user.user_role == "A":
            return True

        # Reportero (R) -> Solo lectura en todos los endpoints
        if user.user_role == "R":
            return request.method in SAFE_METHODS  # Solo GET, HEAD, OPTIONS

        # Operador (O) -> CRUD en 'incident' e 'incident_detail', lectura en otros
        if user.user_role == "O":
            if view.basename in ["incidents", "incident_details"]:
                return True  # Acceso completo a incidentes
            return request.method in SAFE_METHODS  # Solo lectura en otros

        return False  # Bloquear acceso por defecto
