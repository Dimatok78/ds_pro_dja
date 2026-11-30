import pytest
from django.core.exceptions import ValidationError

from catalog.models import Category, Product, ProductDocument, ProductSpec, Series


@pytest.fixture
def category(db):
    return Category.objects.create(name="Линейные массивы", slug="line-arrays")


@pytest.fixture
def series(db, category):
    item = Series.objects.create(name="Серия TAURA", slug="taura")
    item.categories.add(category)
    return item


@pytest.fixture
def product(db, series, category):
    item = Product.objects.create(
        name="Элемент массива TAURA 8",
        slug="taura-8",
        sku="ds-proaudio-taura-8",
        series=series,
    )
    item.categories.add(category)
    return item


def test_category_str(category):
    assert str(category) == "Линейные массивы"


def test_product_links_series_and_category(product, series, category):
    assert product.series == series
    assert product.categories.count() == 1
    assert product.categories.first() == category


def test_product_accepts_several_categories(product, category):
    second = Category.objects.create(name="Точечные источники звука", slug="point-sources")
    product.categories.add(second)

    assert set(product.categories.values_list("slug", flat=True)) == {
        "line-arrays",
        "point-sources",
    }


def test_specs_and_documents_are_attached(product):
    ProductSpec.objects.create(product=product, name="Мощность", value="500 Вт")
    ProductDocument.objects.create(
        product=product,
        title="Руководство CX 112",
        kind=ProductDocument.Kind.MANUAL,
        url="https://example.com/manual.pdf",
    )

    assert product.specs.count() == 1
    assert product.documents.count() == 1


def test_document_requires_file_or_url(product):
    document = ProductDocument(product=product, title="Пустой документ")

    with pytest.raises(ValidationError):
        document.clean()


def test_slug_is_unique(category):
    with pytest.raises(Exception):
        Category.objects.create(name="Дубликат", slug="line-arrays")


def test_product_str(product):
    assert str(product) == "Элемент массива TAURA 8"
