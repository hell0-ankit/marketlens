from django.urls import include, path

urlpatterns = [
    path("auth/", include("apps.accounts.api.v1.urls")),
    # path("companies/", include("apps.companies.api.v1.urls")),
    # path("market/", include("apps.market.api.v1.urls")),
    # path("watchlist/", include("apps.watchlist.api.v1.urls")),
    # path("ipos/", include("apps.ipos.api.v1.urls")),
    # path("integrations/", include("apps.integrations.api.v1.urls")),
]