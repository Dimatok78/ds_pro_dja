import pytest
from rest_framework.test import APIClient

from catalog.models import Category, Product, ProductDocument, ProductSpec, Series


@pytest.fixture
def api():
    return APIClient()


@pytest.fixture
def catalog_data(db):
    category = Category.objects.create(name="Точечные источники звука", slug="point-sources")
    other = Category.objects.create(name="Аксессуары", slug="accessories")
    series = Series.objects.create(name="Серия CX", slug="cx")
    series.categories.add(category)

    first = Product.objects.create(
        name="DS PROAUDIO CX 112",
        product_type="Акустическая система",
        slug="ds-proaudio-cx-112",
        sku="ds-proaudio-cx-112",
        short_description="Пассивная коаксиальная АС",
        series=series,
    )
    first.categories.add(category)
    ProductSpec.objects.create(product=first, name="Мощность", value="500 Вт", sort_order=10)
    ProductDocument.objects.create(
        product=first,
        title="Manual CX 112",
        kind=ProductDocument.Kind.MANUAL,
        url="https://example.com/manual.pdf",
    )

    second = Product.objects.create(
        name="Кронштейн CX 112",
        slug="bracket-cx-112",
        sku="bracket-cx-112",
    )
    second.categories.add(other)

    Product.objects.create(
        name="Снятый с производства",
        slug="archived",
        sku="archived",
        is_published=False,
    )

    return {"category": category, "series": series, "first": first}


@pytest.mark.django_db
def test_products_list_is_paginated(api, catalog_data):
    response = api.get("/api/v1/products/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["count"] == 2
    assert len(payload["results"]) == 2


@pytest.mark.django_db
def test_products_filter_by_category(api, catalog_data):
    response = api.get("/api/v1/products/", {"category": "point-sources"})

    assert response.status_code == 200
    results = response.json()["results"]
    assert [item["slug"] for item in results] == ["ds-proaudio-cx-112"]


@pytest.mark.django_db
def test_products_filter_by_series(api, catalog_data):
    response = api.get("/api/v1/products/", {"series": "cx"})

    assert response.status_code == 200
    assert response.json()["count"] == 1


@pytest.mark.django_db
def test_products_search_by_sku(api, catalog_data):
    response = api.get("/api/v1/products/", {"search": "bracket"})

    assert response.status_code == 200
    assert [item["slug"] for item in response.json()["results"]] == ["bracket-cx-112"]


@pytest.mark.django_db
def test_product_detail_contains_specs_and_documents(api, catalog_data):
    response = api.get("/api/v1/products/ds-proaudio-cx-112/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["name"] == "DS PROAUDIO CX 112"
    assert payload["short_name"] == "CX 112"
    assert payload["product_type"] == "Акустическая система"
    assert payload["series"] == "cx"
    assert payload["category_names"] == ["Точечные источники звука"]
    assert payload["specs"][0]["name"] == "Мощность"
    assert payload["documents"][0]["kind"] == "manual"
    assert payload["images"] == []


@pytest.mark.django_db
def test_unpublished_product_is_hidden(api, catalog_data):
    response = api.get("/api/v1/products/archived/")

    assert response.status_code == 404


@pytest.mark.django_db
def test_categories_list_has_product_counts(api, catalog_data):
    response = api.get("/api/v1/categories/")

    assert response.status_code == 200
    counts = {item["slug"]: item["products_count"] for item in response.json()["results"]}
    assert counts["point-sources"] == 1
    assert counts["accessories"] == 1


@pytest.mark.django_db
def test_series_can_be_filtered_by_category(api, catalog_data):
    response = api.get("/api/v1/series/", {"category": "point-sources"})

    assert response.status_code == 200
    assert [item["slug"] for item in response.json()["results"]] == ["cx"]


@pytest.mark.django_db
def test_openapi_schema_lists_catalog_endpoints(api):
    response = api.get("/api/schema/?format=json")

    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "/api/v1/products/" in paths
    assert "/api/v1/categories/{slug}/" in paths
