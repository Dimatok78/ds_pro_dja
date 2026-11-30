import platform

import django
from django.conf import settings
from django.db import connection
from django.shortcuts import render


def home(request):
    """Техническая стартовая страница Django: состояние сервисов и ссылки."""
    db_version = None
    db_error = None
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version()")
            db_version = cursor.fetchone()[0]
    except Exception as exc:  # noqa: BLE001 — страница диагностики, нужен любой текст ошибки
        db_error = f"{type(exc).__name__}: {exc}"

    context = {
        "django_version": django.get_version(),
        "python_version": platform.python_version(),
        "db_version": db_version,
        "db_error": db_error,
        "db_name": connection.settings_dict.get("NAME"),
        "debug": settings.DEBUG,
    }
    return render(request, "home.html", context)
