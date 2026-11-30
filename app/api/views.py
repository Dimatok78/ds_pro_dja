import platform

import django
from django.conf import settings
from django.core.cache import cache
from django.db import connection
from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import ApiRootSerializer, HealthSerializer


def database_status() -> tuple[bool, str | None]:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version()")
            return True, cursor.fetchone()[0]
    except Exception as exc:  # noqa: BLE001 — диагностика должна пережить любую ошибку
        return False, f"{type(exc).__name__}: {exc}"


def cache_status() -> tuple[bool, str | None]:
    try:
        cache.set("api:healthcheck", "ok", timeout=10)
        return cache.get("api:healthcheck") == "ok", None
    except Exception as exc:  # noqa: BLE001
        return False, f"{type(exc).__name__}: {exc}"


class ApiRootView(APIView):
    """Корень API: краткая информация и ссылки на документацию."""

    @extend_schema(summary="Корень API", responses=ApiRootSerializer)
    def get(self, request):
        return Response(
            {
                "service": "DS PROAUDIO API",
                "version": "v1",
                "docs": request.build_absolute_uri("/api/docs/"),
                "schema": request.build_absolute_uri("/api/schema/"),
                "endpoints": {
                    "categories": request.build_absolute_uri("/api/v1/categories/"),
                    "series": request.build_absolute_uri("/api/v1/series/"),
                    "products": request.build_absolute_uri("/api/v1/products/"),
                    "health": request.build_absolute_uri("/api/v1/health/"),
                },
            }
        )


class HealthView(APIView):
    """Проверка состояния сервисов: приложение, база данных, кэш."""

    @extend_schema(summary="Состояние сервисов", responses=HealthSerializer)
    def get(self, request):
        db_ok, db_info = database_status()
        cache_ok, cache_error = cache_status()

        return Response(
            {
                "status": "ok" if db_ok else "degraded",
                "django": django.get_version(),
                "python": platform.python_version(),
                "debug": settings.DEBUG,
                "database": {
                    "ok": db_ok,
                    "version": db_info if db_ok else None,
                    "error": None if db_ok else db_info,
                },
                "cache": {"ok": cache_ok, "error": cache_error},
            }
        )
