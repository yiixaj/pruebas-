from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from .views import LoginView, OAuthLoginView, OAuthCallbackView

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("oauth/<str:provider>/", OAuthLoginView.as_view(), name="oauth_login"),
    path("oauth/<str:provider>/callback/", OAuthCallbackView.as_view(), name="oauth_callback"),
]
