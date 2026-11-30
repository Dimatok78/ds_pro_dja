"""Импорт каталога из HTML-макета в базу.

Источники:
  * assets/products/products.json — дерево категорий и серий;
  * JSON-LD Product в карточках — название, артикул, описание, изображения;
  * таблица pd-specs — характеристики;
  * ссылки на PDF — документы (скачиваются в медиатеку).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import tempfile
import urllib.request
from collections import OrderedDict
from html import unescape
from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.html import escape
from django.utils.text import slugify
from PIL import Image as PILImage
from wagtail.documents.models import Document
from wagtail.images.models import Image

from catalog.models import (
    Category,
    Product,
    ProductDocument,
    ProductImage,
    ProductSpec,
    Series,
)

MOCKUP = Path(os.environ.get("MOCKUP_DIR", "/mockup"))
CATALOG_JSON = MOCKUP / "assets" / "products" / "products.json"

JSONLD_RE = re.compile(
    r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S | re.I
)
SPECS_RE = re.compile(r'<table[^>]*class="[^"]*pd-specs[^"]*"[^>]*>(.*?)</table>', re.S | re.I)
ROW_RE = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S | re.I)
PDF_RE = re.compile(r'<a[^>]+href="([^"]+\.pdf)"[^>]*>(.*?)</a>', re.S | re.I)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
TYPE_RE = re.compile(r'<div[^>]*class="[^"]*pr-card-type[^"]*"[^>]*>(.*?)</div>', re.S | re.I)
SHORT_RE = re.compile(r'<div[^>]*class="[^"]*pd-short[^"]*"[^>]*>(.*?)</div>', re.S | re.I)


# --- Разбор HTML ------------------------------------------------------------

def clean_text(fragment: str) -> str:
    """Убирает теги, разворачивает <br>, схлопывает пробелы, сохраняет строки."""
    fragment = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.I)
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    text = unescape(fragment)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def parse_specs(html: str) -> list[tuple[str, str]]:
    match = SPECS_RE.search(html)
    if not match:
        return []

    specs: list[tuple[str, str]] = []
    for row in ROW_RE.findall(match.group(1)):
        head = re.search(r"<th[^>]*>(.*?)</th>", row, re.S | re.I)
        cell = re.search(r"<td[^>]*>(.*?)</td>", row, re.S | re.I)
        if not head or not cell:
            continue
        name = clean_text(head.group(1))
        value = clean_text(cell.group(1))
        if name and value:
            specs.append((name, value))
    return specs


def doc_kind(url: str, text: str) -> str:
    haystack = f"{url} {text}".lower()
    if "reestr" in haystack or "реестр" in haystack:
        return ProductDocument.Kind.CERTIFICATE
    if "manual" in haystack or "инструкц" in haystack:
        return ProductDocument.Kind.MANUAL
    if "catalog" in haystack or "каталог" in haystack:
        return ProductDocument.Kind.CATALOG
    if "brief" in haystack or "datasheet" in haystack or "паспорт" in haystack:
        return ProductDocument.Kind.DATASHEET
    return ProductDocument.Kind.OTHER


def parse_pdfs(html: str) -> list[tuple[str, str]]:
    links: OrderedDict[str, str] = OrderedDict()
    for url, text in PDF_RE.findall(html):
        url = url.strip()
        if url not in links:
            links[url] = clean_text(text)
    return list(links.items())


def load_catalog() -> dict:
    data = json.loads(CATALOG_JSON.read_text(encoding="utf-8"))
    categories = []
    item_categories: dict[str, list[str]] = {}
    item_series: dict[str, str] = {}
    item_labels: dict[str, str] = {}

    for category in data.get("categories", []):
        categories.append({"id": category["id"], "name": category["name"]})
        for series in category.get("series", []):
            for group in series.get("groups", []):
                for item in group.get("items", []):
                    slug = item["slug"]
                    item_categories.setdefault(slug, [])
                    if category["id"] not in item_categories[slug]:
                        item_categories[slug].append(category["id"])
                    if series["name"].lower().startswith("серия "):
                        item_series.setdefault(slug, series["name"])
                    item_labels.setdefault(slug, item.get("label", slug))

    return {
        "categories": categories,
        "item_categories": item_categories,
        "item_series": item_series,
        "item_labels": item_labels,
    }


def scan_pages() -> dict[str, dict]:
    pages: dict[str, dict] = {}
    for path in sorted(MOCKUP.glob("p-*.html")):
        html = path.read_text(encoding="utf-8", errors="replace")
        product_ld = None
        for raw in JSONLD_RE.findall(html):
            try:
                block = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if isinstance(block, dict) and block.get("@type") == "Product":
                product_ld = block
                break
        if not product_ld:
            continue

        sku = (product_ld.get("sku") or "").strip()
        if not sku or sku in pages:
            continue

        images = product_ld.get("image") or []
        if isinstance(images, str):
            images = [images]

        h1_match = H1_RE.search(html)
        type_match = TYPE_RE.search(html)
        short_match = SHORT_RE.search(html)

        pages[sku] = {
            "file": path.name,
            "name": clean_text(h1_match.group(1)) if h1_match else "",
            "product_type": clean_text(type_match.group(1)) if type_match else "",
            "short": clean_text(short_match.group(1)) if short_match else "",
            "category_text": product_ld.get("category", ""),
            "description": product_ld.get("description", ""),
            "images": images,
            "specs": parse_specs(html),
            "documents": parse_pdfs(html),
        }
    return pages


# --- Медиа ------------------------------------------------------------------

def image_paths(sku: str, urls: list[str]) -> list[Path]:
    paths: list[Path] = []
    for url in urls:
        relative = url.split("://", 1)[-1].split("/", 1)[-1]
        candidate = MOCKUP / relative
        if candidate.exists():
            paths.append(candidate)

    if not paths:
        folder = MOCKUP / "assets" / "products" / sku
        if folder.is_dir():
            allowed = {".webp", ".jpg", ".jpeg", ".png"}
            files = [p for p in folder.iterdir() if p.suffix.lower() in allowed]
            paths = sorted(files, key=lambda p: p.name)

    return paths


def get_or_create_image(path: Path, title: str, alt: str) -> Image:
    existing = Image.objects.filter(title=title).first()
    if existing:
        return existing

    with PILImage.open(path) as pil:
        width, height = pil.size

    image = Image(title=title, width=width, height=height)
    with path.open("rb") as handle:
        image.file.save(path.name, File(handle), save=False)
    image.save()
    return image


def download(url: str, folder: Path) -> Path:
    name = url.split("?")[0].rstrip("/").split("/")[-1] or "document.pdf"
    destination = folder / name
    request = urllib.request.Request(url, headers={"User-Agent": "DSProAudioImporter/1.0"})
    with urllib.request.urlopen(request, timeout=90) as response, destination.open("wb") as target:
        shutil.copyfileobj(response, target)
    return destination


def get_or_create_document(url: str, folder: Path, cache: dict[str, Document]) -> Document:
    if url in cache:
        return cache[url]

    filename = url.split("?")[0].rstrip("/").split("/")[-1]
    title = Path(filename).stem.replace("_", " ").strip()

    document = Document.objects.filter(title=title).first()
    if document is None:
        downloaded = download(url, folder)
        document = Document(title=title)
        with downloaded.open("rb") as handle:
            document.file.save(downloaded.name, File(handle), save=False)
        document.save()

    cache[url] = document
    return document


# --- Команда ----------------------------------------------------------------

class Command(BaseCommand):
    help = "Импортирует каталог (категории, серии, товары, характеристики, медиа) из макета."

    def add_arguments(self, parser):
        parser.add_argument("--skip-images", action="store_true", help="не переносить изображения")
        parser.add_argument("--skip-documents", action="store_true", help="не скачивать PDF")
        parser.add_argument("--limit", type=int, default=0, help="ограничить число товаров")
        parser.add_argument("--dry-run", action="store_true", help="только показать план")

    def handle(self, *args, **options):
        if not CATALOG_JSON.exists():
            raise SystemExit(
                f"Не найден {CATALOG_JSON}: проверьте монтирование макета (MOCKUP_DIR)."
            )

        catalog = load_catalog()
        pages = scan_pages()
        self.stdout.write(
            f"Каталог: {len(catalog['categories'])} категорий, "
            f"{len(catalog['item_categories'])} уникальных позиций; карточек: {len(pages)}"
        )

        dry_run = options["dry_run"]
        limit = options["limit"] or 0
        stats = {
            "categories": 0,
            "series": 0,
            "products": 0,
            "specs": 0,
            "images": 0,
            "documents": 0,
        }
        errors: list[str] = []
        document_cache: dict[str, Document] = {}

        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)

            # категории
            categories: dict[str, Category] = {}
            for index, item in enumerate(catalog["categories"]):
                if dry_run:
                    stats["categories"] += 1
                    continue
                category, _ = Category.objects.update_or_create(
                    slug=item["id"],
                    defaults={"name": item["name"], "sort_order": index * 10},
                )
                categories[item["id"]] = category
                stats["categories"] += 1

            # серии
            series_objects: dict[str, Series] = {}
            for item_slug, series_name in catalog["item_series"].items():
                short = series_name[len("Серия ") :]
                series_slug = slugify(short)
                if not series_slug or series_slug in series_objects:
                    continue
                if dry_run:
                    series_objects[series_slug] = None  # type: ignore[assignment]
                    stats["series"] += 1
                    continue
                series, _ = Series.objects.update_or_create(
                    slug=series_slug,
                    defaults={"name": series_name},
                )
                series_objects[series_slug] = series
                stats["series"] += 1

            # связи серий с категориями
            if not dry_run:
                for item_slug, series_name in catalog["item_series"].items():
                    series_slug = slugify(series_name[len("Серия ") :])
                    series = series_objects.get(series_slug)
                    if not series:
                        continue
                    for category_id in catalog["item_categories"].get(item_slug, []):
                        if category_id in categories:
                            series.categories.add(categories[category_id])

            # товары
            all_slugs = list(dict.fromkeys(list(catalog["item_categories"]) + list(pages)))
            if limit:
                all_slugs = all_slugs[:limit]

            for index, slug in enumerate(all_slugs, start=1):
                page = pages.get(slug, {})
                label = catalog["item_labels"].get(slug) or slug
                name = page.get("name") or label
                short = page.get("short") or page.get("description", "")
                description = page.get("description", "")

                defaults = {
                    "name": name,
                    "product_type": page.get("product_type", ""),
                    "sku": slug,
                    "short_description": short[:600].strip(),
                    "description": f"<p>{escape(description)}</p>" if description else "",
                    "is_published": True,
                    "sort_order": index * 10,
                }

                if dry_run:
                    stats["products"] += 1
                    continue

                try:
                    with transaction.atomic():
                        product, _ = Product.objects.update_or_create(slug=slug, defaults=defaults)

                        category_ids = catalog["item_categories"].get(slug, [])
                        product.categories.set(
                            [categories[c] for c in category_ids if c in categories]
                        )

                        series_name = catalog["item_series"].get(slug)
                        if series_name:
                            series_slug = slugify(series_name[len("Серия ") :])
                            product.series = series_objects.get(series_slug)
                            product.save(update_fields=["series"])

                        product.specs.all().delete()
                        ProductSpec.objects.bulk_create(
                            [
                                ProductSpec(
                                    product=product,
                                    name=name,
                                    value=value,
                                    sort_order=order * 10,
                                )
                                for order, (name, value) in enumerate(page.get("specs", []))
                            ]
                        )
                        stats["specs"] += len(page.get("specs", []))

                        if not options["skip_images"] and not product.images.exists():
                            for order, path in enumerate(image_paths(slug, page.get("images", []))):
                                title = f"{product.name} — {order + 1:02d}"
                                image = get_or_create_image(path, title, product.name)
                                ProductImage.objects.create(
                                    product=product,
                                    image=image,
                                    alt=product.name,
                                    sort_order=order * 10,
                                )
                                stats["images"] += 1

                        if not options["skip_documents"]:
                            for url, text in page.get("documents", []):
                                if "catalog_files" in url:
                                    continue  # общий каталог не привязываем к товару
                                try:
                                    kind = doc_kind(url, text)
                                    document = get_or_create_document(url, tmp_dir, document_cache)
                                    if not product.documents.filter(file=document).exists():
                                        ProductDocument.objects.create(
                                            product=product,
                                            title=document.title,
                                            kind=kind,
                                            file=document,
                                            sort_order=0,
                                        )
                                        stats["documents"] += 1
                                except Exception as exc:  # noqa: BLE001 — один PDF не должен ронять товар
                                    errors.append(f"{slug} / {url}: {type(exc).__name__}: {exc}")

                    stats["products"] += 1
                except Exception as exc:  # noqa: BLE001 — импорт не должен падать целиком
                    errors.append(f"{slug}: {type(exc).__name__}: {exc}")

                if index % 20 == 0:
                    self.stdout.write(f"  обработано {index}/{len(all_slugs)}")

        self.stdout.write("")
        self.stdout.write(
            "Итог: категорий {categories}, серий {series}, товаров {products}, "
            "характеристик {specs}, изображений {images}, документов {documents}".format(**stats)
        )
        if errors:
            self.stdout.write(self.style.WARNING(f"Ошибок: {len(errors)}"))
            for error in errors[:10]:
                self.stdout.write(f"  - {error}")
        else:
            self.stdout.write(self.style.SUCCESS("Ошибок нет."))
