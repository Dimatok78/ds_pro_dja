"""Сериализаторы API.

Пока описывают служебные ответы; сериализаторы каталога появятся вместе
с моделями Category, Series и Product (этап 2–4 по ТЗ).
"""

from rest_framework import serializers


class DatabaseInfoSerializer(serializers.Serializer):
    ok = serializers.BooleanField()
    version = serializers.CharField(allow_null=True)
    error = serializers.CharField(allow_null=True)


class CacheInfoSerializer(serializers.Serializer):
    ok = serializers.BooleanField()
    error = serializers.CharField(allow_null=True)


class HealthSerializer(serializers.Serializer):
    status = serializers.CharField()
    django = serializers.CharField()
    python = serializers.CharField()
    debug = serializers.BooleanField()
    database = DatabaseInfoSerializer()
    cache = CacheInfoSerializer()


class ApiRootSerializer(serializers.Serializer):
    service = serializers.CharField()
    version = serializers.CharField()
    docs = serializers.CharField()
    schema = serializers.CharField()
    endpoints = serializers.DictField(child=serializers.URLField())
