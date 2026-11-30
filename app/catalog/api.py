"""ViewSet-ы публичного API каталога."""

from django.db.models import Count, Q, QuerySet
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Category, Product, Series
from .serializers import (
    CategorySerializer,
    ProductDetailSerializer,
    ProductListSerializer,
    SeriesSerializer,
)

ORDERING_WHITELIST = {"name", "-name", "sort_order", "-sort_order"}


def filtered_products(query_params) -> QuerySet[Product]:
    queryset = (
        Product.objects.filter(is_published=True)
        .select_related("series")
        .prefetch_related(
            "categories",
            "specs",
            "images__image",
            "documents__file",
        )
    )

    category = query_params.get("category")
    if category:
        queryset = queryset.filter(categories__slug=category)

    series = query_params.get("series")
    if series:
        queryset = queryset.filter(series__slug=series)

    search = query_params.get("search")
    if search:
        queryset = queryset.filter(
            Q(name__icontains=search)
            | Q(sku__icontains=search)
            | Q(short_description__icontains=search)
        )

    ordering = query_params.get("ordering")
    if ordering in ORDERING_WHITELIST:
        queryset = queryset.order_by(ordering)

    return queryset.distinct()


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return (
            Category.objects.filter(is_published=True)
            .annotate(
                products_count=Count(
                    "products",
                    filter=Q(products__is_published=True),
                    distinct=True,
                )
            )
            .order_by("sort_order", "name")
        )


class SeriesViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SeriesSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        queryset = (
            Series.objects.filter(is_published=True)
            .annotate(
                products_count=Count(
                    "products",
                    filter=Q(products__is_published=True),
                    distinct=True,
                )
            )
            .prefetch_related("categories")
            .order_by("sort_order", "name")
        )

        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(categories__slug=category)

        return queryset.distinct()


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return filtered_products(self.request.query_params)

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProductDetailSerializer
        return ProductListSerializer
