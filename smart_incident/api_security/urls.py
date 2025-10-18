from django.urls import path, include
from rest_framework import routers
from .views import (
    UserViewSet,
    GroupViewSet,
    ClusterViewSet,
    TeamViewSet,
    IncidentViewSet,
    IncidentDetailViewSet,
    IncidentLogViewSet,
    BusinessUnitViewSet,
    UserGroupViewSet,
    ViewViewSet,
    GroupViewViewSet,
    UserWithGroupsViewSet,
    GroupWithViewViewSet,
)

router = routers.DefaultRouter()
router.register(r"users", UserViewSet, basename="users")
router.register(r"groups", GroupViewSet, basename="groups")
router.register(r"clusters", ClusterViewSet, basename="clusters")
router.register(r"teams", TeamViewSet, basename="teams")
router.register(r"incidents", IncidentViewSet, basename="incidents")
router.register(r"indicent-details", IncidentDetailViewSet, basename="indicent-details")
router.register(r"incidents-logs", IncidentLogViewSet, basename="incidents-log")
router.register(r"business-units", BusinessUnitViewSet, basename="business-units")
router.register(r"user-groups", UserGroupViewSet, basename="user-groups")
router.register(r"views", ViewViewSet, basename="views")
router.register(r"group-views", GroupViewViewSet, basename="group-views")
router.register(r"user-with-group", UserWithGroupsViewSet, basename="user-with-group")
router.register(r"group-with-view", GroupWithViewViewSet, basename="group-with-view")

urlpatterns = [path("", include(router.urls))]
