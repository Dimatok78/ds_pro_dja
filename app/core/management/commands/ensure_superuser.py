"""Создаёт администратора из переменных окружения при старте контейнера.

Удобно для первого запуска: не нужно вручную заходить в контейнер и
выполнять createsuperuser. Если пользователь уже существует — ничего не делает.
"""

import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Создаёт суперпользователя из DJANGO_SUPERUSER_* (если его ещё нет)."

    def handle(self, *args, **options):
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin").strip() or "admin"

        if not email or not password:
            self.stdout.write(
                "DJANGO_SUPERUSER_EMAIL/PASSWORD не заданы — пропускаю создание админа."
            )
            return

        User = get_user_model()
        if User.objects.filter(username=username).exists():
            self.stdout.write(f"Пользователь {username} уже существует — пропускаю.")
            return

        User.objects.create_superuser(username=username, email=email, password=password)
        self.stdout.write(self.style.SUCCESS(f"Создан суперпользователь {username} ({email})."))
