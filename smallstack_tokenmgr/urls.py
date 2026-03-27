"""URL configuration for the Token Manager app."""

from django.urls import path

from . import views

app_name = "tokenmgr"

urlpatterns = [
    # Custom views first (match before CRUDView's <pk>/ pattern)
    path("create/", views.TokenCreateView.as_view(), name="token-create"),
    path("<int:pk>/reveal/", views.TokenRevealView.as_view(), name="token-reveal"),
    path("<int:pk>/revoke/", views.TokenRevokeView.as_view(), name="token-revoke"),
    path("<int:pk>/stats/", views.TokenStatsView.as_view(), name="token-stats"),
    # CRUDView-generated list and detail
    *views.TokenCRUDView.get_urls(),
]
