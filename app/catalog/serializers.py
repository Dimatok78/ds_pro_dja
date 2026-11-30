"""Сериализаторы публичного API каталога."""

from rest_framework import serializers

from .models import Category, Product, ProductDocument, ProductImage, ProductSpec, Series


def absolute_url(request, url: str | None) -> str | None:
    if not url:
        return None
    return request.build_absolute_uri(url) if request else url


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
        request = self.context.get("request")
        return absolute_url(request, obj.image.file.url)


class ProductDocumentSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    kind_display = serializers.CharField(source="get_kind_display", read_only=True)

    class Meta:
        model = ProductDocument
        fields = ("id", "title", "kind", "kind_display", "url", "sort_order")

    def get_url(self, obj: ProductDocument) -> str | None:
        request = self.context.get("request")
        if obj.file_id:
            return absolute_url(request, obj.file.url)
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
        request = self.context.get("request")
        return {
            "url": absolute_url(request, first.image.file.url),
            "alt": first.alt,
            "width": first.image.width,
            "height": first.image.height,
        }

    def get_detail_url(self, obj: Product) -> str:
        request = self.context.get("request")
        path = f"/api/v1/products/{obj.slug}/"
        return request.build_absolute_uri(path) if request else path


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
