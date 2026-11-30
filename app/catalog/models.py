"""Каталог продукции: категории, серии, товары, характеристики, медиа."""

from django.core.exceptions import ValidationError
from django.db import models
from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.documents.models import Document
from wagtail.fields import RichTextField
from wagtail.images.models import Image
from wagtail.search import index
from wagtail.snippets.models import register_snippet


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField("создано", auto_now_add=True)
    updated_at = models.DateTimeField("обновлено", auto_now=True)

    class Meta:
        abstract = True


class SEOModel(models.Model):
    """Поля метатегов, редактируемые в CMS (п. 6.12.2 ТЗ)."""

    seo_title = models.CharField("title", max_length=70, blank=True)
    seo_description = models.CharField("description", max_length=160, blank=True)

    class Meta:
        abstract = True


@register_snippet
class Category(ClusterableModel, TimeStampedModel, SEOModel):
    name = models.CharField("название", max_length=150)
    slug = models.SlugField("slug", max_length=80, unique=True, help_text="латиницей, как в макете")
    description = RichTextField("описание", blank=True)
    sort_order = models.PositiveIntegerField("порядок", default=0)
    is_published = models.BooleanField("опубликовано", default=True)

    panels = [
        FieldPanel("name"),
        FieldPanel("slug"),
        FieldPanel("description"),
        FieldPanel("sort_order"),
        FieldPanel("is_published"),
        MultiFieldPanel([FieldPanel("seo_title"), FieldPanel("seo_description")], "SEO"),
    ]

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "категории"
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name


@register_snippet
class Series(ClusterableModel, TimeStampedModel, SEOModel):
    categories = models.ManyToManyField(
        Category,
        verbose_name="категории",
        related_name="series",
        blank=True,
        help_text="серия может относиться к нескольким категориям",
    )
    name = models.CharField("название", max_length=150)
    slug = models.SlugField("slug", max_length=80, unique=True)
    description = RichTextField("описание", blank=True)
    sort_order = models.PositiveIntegerField("порядок", default=0)
    is_published = models.BooleanField("опубликовано", default=True)

    panels = [
        FieldPanel("categories"),
        FieldPanel("name"),
        FieldPanel("slug"),
        FieldPanel("description"),
        FieldPanel("sort_order"),
        FieldPanel("is_published"),
        MultiFieldPanel([FieldPanel("seo_title"), FieldPanel("seo_description")], "SEO"),
    ]

    class Meta:
        verbose_name = "серия"
        verbose_name_plural = "серии"
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name


@register_snippet
class Product(ClusterableModel, TimeStampedModel, SEOModel):
    name = models.CharField("название", max_length=200, help_text="как в H1 карточки")
    product_type = models.CharField(
        "тип изделия",
        max_length=120,
        blank=True,
        help_text="например, «Элемент массива» — подзаголовок под H1",
    )
    slug = models.SlugField(
        "slug", max_length=120, unique=True, help_text="латиницей, как в макете"
    )
    sku = models.CharField("артикул", max_length=120, unique=True, blank=True)
    categories = models.ManyToManyField(
        Category,
        verbose_name="категории",
        related_name="products",
        blank=True,
        help_text="товар может входить в несколько категорий",
    )
    series = models.ForeignKey(
        Series,
        verbose_name="серия",
        related_name="products",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    short_description = models.TextField(
        "краткое описание", blank=True, help_text="для карточек и метатегов"
    )
    description = RichTextField("полное описание", blank=True)
    is_published = models.BooleanField("опубликовано", default=True)
    sort_order = models.PositiveIntegerField("порядок", default=0)

    panels = [
        FieldPanel("name"),
        FieldPanel("product_type"),
        FieldPanel("slug"),
        FieldPanel("sku"),
        FieldPanel("categories"),
        FieldPanel("series"),
        FieldPanel("short_description"),
        FieldPanel("description"),
        FieldPanel("sort_order"),
        FieldPanel("is_published"),
        MultiFieldPanel(
            [
                InlinePanel("specs", label="Характеристики"),
                InlinePanel("images", label="Изображения"),
                InlinePanel("documents", label="Документы"),
            ],
            "Состав карточки",
        ),
        MultiFieldPanel([FieldPanel("seo_title"), FieldPanel("seo_description")], "SEO"),
    ]

    search_fields = [
        index.SearchField("name"),
        index.SearchField("sku"),
        index.SearchField("short_description"),
        index.FilterField("is_published"),
    ]

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "товары"
        ordering = ["sort_order", "name"]
        indexes = [models.Index(fields=["slug"]), models.Index(fields=["sku"])]

    def __str__(self) -> str:
        return self.name

    @property
    def short_name(self) -> str:
        """Название для карточек: без префикса бренда («TAURA 8» вместо «DS PROAUDIO TAURA 8»)."""
        return self.name.removeprefix("DS PROAUDIO ").strip()


class ProductSpec(models.Model):
    product = ParentalKey(
        Product,
        verbose_name="товар",
        related_name="specs",
        on_delete=models.CASCADE,
    )
    group = models.CharField("группа", max_length=100, blank=True)
    name = models.CharField("характеристика", max_length=200)
    value = models.TextField("значение")
    sort_order = models.PositiveIntegerField("порядок", default=0)

    panels = [
        FieldPanel("group"),
        FieldPanel("name"),
        FieldPanel("value"),
        FieldPanel("sort_order"),
    ]

    class Meta:
        verbose_name = "характеристика"
        verbose_name_plural = "характеристики"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return f"{self.name}: {self.value[:40]}"


class ProductImage(models.Model):
    product = ParentalKey(
        Product,
        verbose_name="товар",
        related_name="images",
        on_delete=models.CASCADE,
    )
    image = models.ForeignKey(
        Image,
        verbose_name="изображение",
        related_name="+",
        on_delete=models.PROTECT,
    )
    alt = models.CharField("alt", max_length=200, blank=True)
    sort_order = models.PositiveIntegerField("порядок", default=0)

    panels = [FieldPanel("image"), FieldPanel("alt"), FieldPanel("sort_order")]

    class Meta:
        verbose_name = "изображение товара"
        verbose_name_plural = "изображения товара"
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return self.alt or f"Изображение #{self.pk}"


class ProductDocument(models.Model):
    class Kind(models.TextChoices):
        DATASHEET = "datasheet", "Даташит"
        MANUAL = "manual", "Руководство"
        CERTIFICATE = "certificate", "Сертификат"
        CATALOG = "catalog", "Каталог"
        OTHER = "other", "Другое"

    product = ParentalKey(
        Product,
        verbose_name="товар",
        related_name="documents",
        on_delete=models.CASCADE,
    )
    title = models.CharField("название", max_length=200)
    kind = models.CharField("тип", max_length=20, choices=Kind.choices, default=Kind.OTHER)
    file = models.ForeignKey(
        Document,
        verbose_name="файл",
        related_name="+",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    url = models.URLField(
        "внешняя ссылка",
        blank=True,
        help_text="если документа нет в медиатеке — ссылка на PDF",
    )
    sort_order = models.PositiveIntegerField("порядок", default=0)

    panels = [
        FieldPanel("title"),
        FieldPanel("kind"),
        FieldPanel("file"),
        FieldPanel("url"),
        FieldPanel("sort_order"),
    ]

    class Meta:
        verbose_name = "документ товара"
        verbose_name_plural = "документы товара"
        ordering = ["sort_order", "id"]

    def clean(self) -> None:
        if not self.file and not self.url:
            raise ValidationError("Укажите файл или внешнюю ссылку на документ.")

    def __str__(self) -> str:
        return self.title
