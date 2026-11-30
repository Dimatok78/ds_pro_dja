#!/usr/bin/env python3
"""Инвентаризация HTML-макета DS ProAudio.

Сканирует страницы макета, собирает:
  * заголовки, meta, h1/h2, количество изображений и видео;
  * блоки JSON-LD (schema.org) и поля товаров;
  * формы и их атрибуты;
  * структуру каталога products.json.

Результат: docs/inventory.md (отчёт) и docs/inventory.json (сырые данные).

Запуск (из папки проекта):
    python scripts/inventory.py
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

MOCKUP = Path(r"D:\My Projects\ds-proaudio new temp")
OUT_DIR = Path(__file__).resolve().parent.parent / "docs"


class PageScan(HTMLParser):
    """Вытаскивает из одной HTML-страницы всё, что нужно для инвентаризации."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self._title_parts: list[str] = []

        self.h1: list[str] = []
        self._in_h1 = False
        self._h1_parts: list[str] = []

        self.h2 = 0
        self.lang = ""
        self.meta: dict[str, str] = {}
        self.canonical = ""
        self.images = 0
        self.videos = 0
        self.forms: list[dict] = []
        self.inputs = 0
        self.jsonld: list[dict] = []
        self.css: set[str] = set()
        self.js: set[str] = set()

        self._in_script = False
        self._script_type = ""
        self._script_parts: list[str] = []

    # -- разбор ---------------------------------------------------------
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}

        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title":
            self._in_title = True
            self._title_parts = []
        elif tag == "h1":
            self._in_h1 = True
            self._h1_parts = []
        elif tag == "h2":
            self.h2 += 1
        elif tag == "img":
            self.images += 1
        elif tag == "video":
            self.videos += 1
        elif tag == "meta":
            key = a.get("name") or a.get("property") or ""
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canonical = a.get("href", "")
            if a.get("rel") == "stylesheet" and a.get("href"):
                self.css.add(a["href"].split("?")[0])
        elif tag == "script":
            src = a.get("src", "")
            if src:
                self.js.add(src.split("?")[0])
            self._in_script = True
            self._script_type = a.get("type", "").lower()
            self._script_parts = []
        elif tag == "form":
            self.forms.append(
                {
                    "action": a.get("action", ""),
                    "method": a.get("method", "get"),
                    "class": a.get("class", ""),
                }
            )
        elif tag == "input":
            self.inputs += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self.title = "".join(self._title_parts).strip()
            self._in_title = False
        elif tag == "h1" and self._in_h1:
            text = re.sub(r"\s+", " ", "".join(self._h1_parts)).strip()
            if text:
                self.h1.append(text)
            self._in_h1 = False
        elif tag == "script" and self._in_script:
            if "ld+json" in self._script_type:
                raw = "".join(self._script_parts).strip()
                try:
                    self.jsonld.append(json.loads(raw))
                except json.JSONDecodeError:
                    pass
            self._in_script = False
            self._script_type = ""
            self._script_parts = []

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_parts.append(data)
        if self._in_h1:
            self._h1_parts.append(data)
        if self._in_script:
            self._script_parts.append(data)


# --- Классификация страниц --------------------------------------------------

RULES = [
    ("Товар (карточка)", ("p-",)),
    ("Серия продукции", ("series-",)),
    ("Каталог / категории", ("products",)),
    ("Технологии", ("tech-", "technologies")),
    ("Блог", ("blog",)),
    ("Аренда", ("rent",)),
    ("Отрасль: корпоративный сектор", ("corp-", "corporate")),
    ("Отрасль: HoReCa", ("hosp-", "hospitality")),
    ("Отрасль: образование", ("edu-", "education")),
    ("Отрасль: развлечения", ("ent-", "entertainment", "leisure", "circus")),
    ("Отрасль: спорт", ("sport",)),
    ("Отрасль: культура и религия", ("rel-", "culture", "theatres", "museums", "concert-halls", "religious", "gov")),
    ("Отрасль: прочее", ("outdoor",)),
    ("Компания", ("about", "history", "philosophy", "faces", "clients", "reviews", "seminars", "portfolio", "showroom", "production", "where-to-buy", "contacts", "support", "warranty", "delivery", "docs", "prices", "demo", "consultation", "dk", "application")),
    ("Сервис / документы", ("privacy", "consent", "404", "site", "robots", "sitemap", "llms")),
]


def classify(path: Path) -> str:
    name = path.stem.lower()
    for label, prefixes in RULES:
        if any(name.startswith(p) for p in prefixes):
            return label
    return "Прочее / служебное"


def scan_page(path: Path) -> dict:
    parser = PageScan()
    text = path.read_text(encoding="utf-8", errors="replace")
    parser.feed(text)
    parser.close()

    products = [
        b
        for b in parser.jsonld
        if isinstance(b, dict) and b.get("@type") == "Product"
    ]
    return {
        "file": path.name,
        "title": parser.title,
        "description": parser.meta.get("description", ""),
        "lang": parser.lang,
        "h1": parser.h1,
        "h2": parser.h2,
        "images": parser.images,
        "videos": parser.videos,
        "forms": parser.forms,
        "inputs": parser.inputs,
        "jsonld_types": [b.get("@type") for b in parser.jsonld if isinstance(b, dict)],
        "products": [
            {
                "name": p.get("name", ""),
                "sku": p.get("sku", ""),
                "category": p.get("category", ""),
                "description": p.get("description", ""),
                "has_offers": "offers" in p,
                "images": len(p.get("image", []) or []),
            }
            for p in products
        ],
        "css": sorted(parser.css),
        "js": sorted(parser.js),
        "size_kb": round(path.stat().st_size / 1024, 1),
    }


def walk_catalog(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    categories = data.get("categories", [])
    series = 0
    groups = 0
    items = 0
    slugs: list[str] = []
    for cat in categories:
        for s in cat.get("series", []):
            series += 1
            for g in s.get("groups", []):
                groups += 1
                for it in g.get("items", []):
                    items += 1
                    slugs.append(it.get("slug", ""))
    return {
        "source": data.get("source", ""),
        "categories": len(categories),
        "category_names": [c.get("name", "") for c in categories],
        "series": series,
        "groups": groups,
        "items": items,
        "unique_slugs": len(set(slugs)),
    }


def fmt_table(rows: list[tuple], headers: tuple) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def main() -> None:
    ru_pages = sorted(p for p in MOCKUP.glob("*.html"))
    en_pages = sorted(p for p in (MOCKUP / "en").glob("*.html"))

    ru_scan = {p.name: scan_page(p) for p in ru_pages}
    en_scan = {p.name: scan_page(p) for p in en_pages}

    # --- агрегаты по разделам ---
    by_group: dict[str, list[dict]] = defaultdict(list)
    for name, info in ru_scan.items():
        by_group[classify(Path(name))].append(info)

    group_rows = []
    for label, items in sorted(by_group.items(), key=lambda kv: -len(kv[1])):
        size = sum(i["size_kb"] for i in items)
        group_rows.append((label, len(items), f"{size / 1024:.1f}", items[0]["file"]))

    # --- товары ---
    product_pages = [i for i in ru_scan.values() if i["products"]]
    product_fields: Counter = Counter()
    for page in product_pages:
        for prod in page["products"]:
            for key in prod:
                if prod[key]:
                    product_fields[key] += 1

    # --- формы ---
    form_counter: Counter = Counter()
    for name, info in {**ru_scan, **en_scan}.items():
        for form in info["forms"]:
            form_counter[(form["action"], form["method"], form["class"])] += 1

    # --- технологии ---
    css_counter: Counter = Counter()
    js_counter: Counter = Counter()
    for info in {**ru_scan, **en_scan}.values():
        css_counter.update(info["css"])
        js_counter.update(info["js"])

    catalog = walk_catalog(MOCKUP / "assets" / "products" / "products.json")

    # --- отчёт ---
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    total_ru_kb = sum(i["size_kb"] for i in ru_scan.values())
    total_en_kb = sum(i["size_kb"] for i in en_scan.values())

    jsonld_pages = sum(1 for i in ru_scan.values() if i["jsonld_types"])
    schema_pages = sum(1 for i in ru_scan.values() if i["products"])

    lines: list[str] = []
    add = lines.append
    add("# Инвентаризация макета DS ProAudio\n")
    add(f"Источник: `{MOCKUP}`\n")
    add("Отчёт сгенерирован скриптом `scripts/inventory.py`.\n")

    add("## 1. Общие цифры\n")
    add(fmt_table(
        [
            ("Русских страниц", len(ru_scan), f"{total_ru_kb / 1024:.1f} МБ"),
            ("Английских страниц", len(en_scan), f"{total_en_kb / 1024:.1f} МБ"),
            ("Страниц со schema.org JSON-LD", jsonld_pages, ""),
            ("Карточек товара (schema.org Product)", schema_pages, ""),
            ("Уникальных CSS-файлов", len(css_counter), ""),
            ("Уникальных JS-файлов", len(js_counter), ""),
        ],
        ("Показатель", "Значение", "Объём"),
    ))

    add("\n## 2. Разделы (русские страницы)\n")
    add(fmt_table(group_rows, ("Раздел", "Страниц", "Объём, МБ", "Пример")))
    add("\nАнглийская версия (`en/`) повторяет ту же структуру.")
    add("")

    add("## 3. Структурированные данные\n")
    add(f"JSON-LD найден на {jsonld_pages} русских страницах. Основные типы:")
    type_counter: Counter = Counter()
    for info in ru_scan.values():
        type_counter.update(t for t in info["jsonld_types"] if t)
    add(fmt_table([(t, c) for t, c in type_counter.most_common()], ("Тип schema.org", "Страниц")))
    add("")

    add("## 4. Карточка товара\n")
    add(f"Карточек с типом `Product`: **{schema_pages}**. Заполненность полей:\n")
    add(fmt_table([(field, count) for field, count in product_fields.most_common()], ("Поле", "Карточек")))
    add("")
    if product_pages:
        sample = product_pages[0]["products"][0]
        add("Пример (первая карточка):\n")
        add("```json")
        add(json.dumps(sample, ensure_ascii=False, indent=2))
        add("```")
    add("")
    add("Цена и предложения (`offers`) в разметке отсутствуют — каталог без цен, "
        "что соответствует сайту производителя (продажи через дилеров).")
    add("")

    add("## 5. Формы\n")
    add(fmt_table(
        [(action or "(без action)", method, cls or "(без класса)", count) for (action, method, cls), count in form_counter.most_common()],
        ("action", "method", "class", "Страниц"),
    ))
    add("")
    add("Обработчик в макете — `api/lead.php`. При переносе на Django его заменяет view + модель заявки.")
    add("")

    add("## 6. Каталог products.json\n")
    add(fmt_table(
        [
            ("Категорий", catalog["categories"]),
            ("Серий", catalog["series"]),
            ("Групп", catalog["groups"]),
            ("Позиций", catalog["items"]),
            ("Уникальных slug", catalog["unique_slugs"]),
        ],
        ("Показатель", "Значение"),
    ))
    add("")
    add(f"Источник данных: {catalog['source']}")
    add("")
    add("Категории: " + ", ".join(catalog["category_names"]))
    add("")

    add("## 7. Внешние технологии\n")
    add("Самые используемые CSS:")
    add(fmt_table([(name, count) for name, count in css_counter.most_common(8)], ("Файл", "Страниц")))
    add("\nСамые используемые JS:")
    add(fmt_table([(name, count) for name, count in js_counter.most_common(10)], ("Файл", "Страниц")))
    add("")

    add("## 8. Черновик модели данных\n")
    add("""По содержимому макета вырисовываются сущности:

| Сущность | Поля (из разметки) |
|---|---|
| Категория | название, slug, порядок |
| Серия | название, slug, категория |
| Товар | название, slug, SKU, категория, серия, описание, характеристики, изображения (галерея), документы (PDF) |
| Технология | заголовок, slug, текст, иллюстрации |
| Проект / инсталляция | название, отрасль, описание, фото |
| Отрасль | название, slug, текст, кейсы |
| Статья блога | заголовок, slug, дата, текст, обложка |
| Заявка (форма) | имя, телефон, email, комментарий, страница-источник, дата |
| Страница (текстовая) | заголовок, slug, SEO-поля, содержимое |
""")

    add("## 9. Что это значит для переноса\n")
    add("""1. HTML сгенерирован по шаблонам: карточки товаров однотипны, значит парсинг надёжен,
   а вёрстку можно один раз превратить в Django-шаблон и переиспользовать.
2. У товаров уже есть machine-readable разметка (`Product`: name, sku, category, description,
   image), поэтому импорт каталога можно строить на JSON-LD, а не на регулярках по вёрстке.
3. `products.json` даёт готовое дерево «категория → серия → группа → позиция» — это скелет
   моделей каталога.
4. Формы ведут на `api/lead.php` — потребуется своя модель заявки и обработчик.
5. Английская версия — полный дубль структуры, значит нужна мультиязычность
   (`django-modeltranslation` или отдельные поля `_en`).
""")

    report = "\n".join(lines)
    (OUT_DIR / "inventory.md").write_text(report, encoding="utf-8")

    raw = {
        "ru": ru_scan,
        "en": en_scan,
        "catalog": catalog,
        "forms": [
            {"action": a, "method": m, "class": c, "pages": n}
            for (a, m, c), n in form_counter.most_common()
        ],
        "css": dict(css_counter),
        "js": dict(js_counter),
    }
    (OUT_DIR / "inventory.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Готово: {OUT_DIR / 'inventory.md'}")
    print(f"Страниц: RU={len(ru_scan)}, EN={len(en_scan)}, товаров={schema_pages}")


if __name__ == "__main__":
    main()
