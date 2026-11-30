"""Сериализаторы публичного API каталога."""

from rest_framework import serializers

from .models import Category, Product, ProductDocument, ProductImage, ProductSpec, Series


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "slug",
            "description",
            "sort_order",
            "products_count",
            "seo_title",
            "seo_description",
        )


class SeriesSerializer(serializers.ModelSerializer):
    categories = serializers.SlugRelatedField(many=True, read_only=True, slug_field="slug")
    products_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Series
        fields = (
            "id",
            "name",
            "slug",
            "categories",
            "description",
            "sort_order",
            "products_count",
            "seo_title",
            "seo_description",
        )


class ProductSpecSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSpec
        fields = ("group", "name", "value", "sort_order")


class ProductImageSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    width = serializers.IntegerField(source="image.width", read_only=True)
    height = serializers.IntegerField(source="image.height", read_only=True)

    class Meta:
        model = ProductImage
        fields = ("id", "url", "alt", "width", "height", "sort_order")

    def get_url(self, obj: ProductImage) -> str | None:
        # Относительный URL: браузер запрашивает тот же домен, Nginx/прокси
        # направляет /media на Django. Абсолютный адрес с внутренним хостом
        # контейнера (web:8000) браузеру недоступен.
        return obj.image.file.url or None


class ProductDocumentSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    kind_display = serializers.CharField(source="get_kind_display", read_only=True)

    class Meta:
        model = ProductDocument
        fields = ("id", "title", "kind", "kind_display", "url", "sort_order")

    def get_url(self, obj: ProductDocument) -> str | None:
        if obj.file_id:
            return obj.file.url
        return obj.url or None


class ProductListSerializer(serializers.ModelSerializer):
    categories = serializers.SlugRelatedField(many=True, read_only=True, slug_field="slug")
    series = serializers.SlugRelatedField(read_only=True, slug_field="slug")
    series_name = serializers.CharField(source="series.name", read_only=True, default=None)
    short_name = serializers.CharField(read_only=True)
    image = serializers.SerializerMethodField()
    detail_url = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "short_name",
            "product_type",
            "slug",
            "sku",
            "short_description",
            "categories",
            "series",
            "series_name",
            "image",
            "detail_url",
        )

    def get_image(self, obj: Product) -> dict | None:
        images = list(obj.images.all())
        if not images:
            return None
        first = images[0]
        return {
            "url": first.image.file.url,
            "alt": first.alt,
            "width": first.image.width,
            "height": first.image.height,
        }

    def get_detail_url(self, obj: Product) -> str:
        return f"/api/v1/products/{obj.slug}/"


class ProductDetailSerializer(ProductListSerializer):
    specs = ProductSpecSerializer(many=True, read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    documents = ProductDocumentSerializer(many=True, read_only=True)
    category_names = serializers.SerializerMethodField()

    class Meta(ProductListSerializer.Meta):
        fields = ProductListSerializer.Meta.fields + (
            "description",
            "category_names",
            "specs",
            "images",
            "documents",
            "seo_title",
            "seo_description",
        )

    def get_category_names(self, obj: Product) -> list[str]:
        return [category.name for category in obj.categories.all()]
