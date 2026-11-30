import pytest
from django.test import Client


@pytest.mark.django_db
def test_health_endpoint_reports_services():
    response = Client().get("/api/v1/health/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["database"]["ok"] is True
    assert payload["django"]


@pytest.mark.django_db
def test_api_root_lists_docs():
    response = Client().get("/api/v1/")

    assert response.status_code == 200
    assert response.json()["service"] == "DS PROAUDIO API"


def test_openapi_schema_is_available():
    response = Client().get("/api/schema/")

    assert response.status_code == 200
