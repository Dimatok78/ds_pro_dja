from django.urls import include, path
from rest_framework.routers import SimpleRouter

from catalog.api import CategoryViewSet, ProductViewSet, SeriesViewSet

from . import views

router = SimpleRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("series", SeriesViewSet, basename="series")
router.register("products", ProductViewSet, basename="product")

urlpatterns = [
    path("", views.ApiRootView.as_view(), name="api-root"),
    path("health/", views.HealthView.as_view(), name="health"),
    path("", include(router.urls)),
]
