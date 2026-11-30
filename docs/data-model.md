# Модель данных каталога

Источник модели — не абстрактная схема, а сам макет:

- `assets/products/products.json` — дерево «категория → серия → группа → позиция»;
- JSON-LD `Product` в 91 карточке — `name`, `sku`, `category`, `description`, `image`;
- таблица `pd-specs` в карточках — пары «характеристика → значение» (15 строк у CX 112);
- PDF-документы — руководства, реестр, каталог (внешние ссылки на `ds-proaudio.ru`).

## Схема

```mermaid
erDiagram
    Category ||--o{ Series : "содержит"
    Category }o--o{ Product : "категории товара"
    Series ||--o{ Product : "серия"
    Product ||--o{ ProductSpec : "характеристики"
    Product ||--o{ ProductImage : "изображения"
    Product ||--o{ ProductDocument : "документы"

    Category {
        string name
        slug slug UK
        richtext description
        int sort_order
        bool is_published
        string seo_title
        string seo_description
    }
    Series {
        string name
        slug slug UK
        fk category
        richtext description
        int sort_order
    }
    Product {
        string name
        slug slug UK
        string sku UK
        m2m categories
        fk series
        text short_description
        richtext description
        bool is_published
    }
    ProductSpec {
        fk product
        string group
        string name
        text value
        int sort_order
    }
    ProductImage {
        fk product
        fk image
        string alt
        int sort_order
    }
    ProductDocument {
        fk product
        string title
        enum kind
        fk file
        url url
    }
```

## Решения

| Решение | Причина |
|---|---|
| `categories` — многие-ко-многим | в `products.json` 161 позиция при 88 уникальных slug: товар встречается в нескольких группах |
| `slug` задаётся вручную | Django `slugify` не транслитерирует кириллицу — «Акустическая система» превратилась бы в пустую строку; slug берём из макета (`ds-proaudio-cx-112`) |
| `sku` уникален, но не обязателен | в JSON-LD артикул есть у всех 91 карточки, но у аксессуаров возможны дубли |
| характеристики — плоские `name`/`value` + необязательная `group` | в макете таблица без групп; `group` оставлена на будущее, чтобы не менять схему при появлении подзаголовков |
| документ: файл **или** внешняя ссылка | в макете PDF лежат на старом сайте; при импорте сохраняем ссылку, позже заменяем на файл в медиатеке |
| изображения — `wagtailimages.Image` | нужна медиатека, ресайз и WebP, а не просто файл в поле |
| серия связана с категориями многие-ко-многим | в макете «Серия CX» входит в три категории: компактные комплекты, точечные источники, реестровое оборудование |
| SEO-поля на категории, серии, товаре | требования п. 6.12.2 ТЗ: уникальные title и description |
| публикуемость (`is_published`) везде | черновики не должны попадать в API и sitemap |

## Что из этого следует для импорта

1. Категории и серии создаются из `products.json` (11 и 24).
2. Товары — из JSON-LD: `name`, `sku`, `category` (текстом → поиск категории по названию), `description`.
3. Характеристики — парсинг `table.pd-specs`: `th` → `name`, `td` → `value`, порядок строк сохраняется.
4. Изображения — `assets/products/<slug>/*.webp`, привязка к товару и порядок по имени файла.
5. Документы — ссылки из карточки с типом по названию файла (`Manual_*` → руководство, `Reestr_*` → сертификат).
6. Дубли по `sku` объединяются, связи категорий добавляются, а не перезаписываются.

## Результат импорта

| Сущность | Количество |
|---|---|
| Категории | 11 |
| Серии | 10 |
| Товары | 91 (88 из каталога + 3 карточки без позиции в `products.json`) |
| Характеристики | 1008 |
| Изображения | 301 |
| Документы | 96 привязок к 53 уникальным PDF |

Медиатека занимает около 306 МБ. 13 товаров остались без изображений, 29 — без характеристик:
у них нет карточек в макете (аксессуары, крепёж), это ожидаемо и помечено для контент-менеджера.

