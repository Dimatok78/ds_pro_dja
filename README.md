# DS ProAudio — рабочий стек

Стек собран по техническому заданию: **Django + DRF + Wagtail** на бэкенде,
**Vue 3 + Nuxt 3 (SSR)** на фронтенде, **PostgreSQL** и **Redis** в Docker.

## Состав

| Слой | Технология | Версия |
|---|---|---|
| Backend | Python + Django | 3.13 / 5.2 LTS |
| API | Django REST Framework + drf-spectacular | 3.18 / 0.30 |
| CMS | Wagtail | 7.4.4 LTS |
| База данных | PostgreSQL | 17 |
| Кэш и очереди | Redis | 7 |
| Frontend | Vue 3 + Nuxt 3 (SSR) + TypeScript | 3.5 / 3.21 |
| Состояние | Pinia | 3.0 |
| Сборка | Vite + Node.js | 22 LTS |
| Тесты | pytest-django, Vitest | — |
| Линтеры | ruff, ESLint, Prettier | — |

## Адреса

| Что | Адрес | Доступ |
|---|---|---|
| Сайт (Nuxt, SSR) | http://localhost:3000 | — |
| API | http://localhost:8000/api/v1/ | — |
| Swagger | http://localhost:8000/api/docs/ | — |
| OpenAPI-схема | http://localhost:8000/api/schema/ | — |
| CMS Wagtail | http://localhost:8000/cms/ | логин и пароль — в `.env` (`DJANGO_SUPERUSER_*`) |
| Админка Django | http://localhost:8000/admin/ | те же, что в CMS |
| Техническая страница Django | http://localhost:8000/ | — |
| Adminer (база) | http://localhost:8081 | параметры подключения — в `.env` (`POSTGRES_*`, сервер `db`) |

Учётные данные в репозитории не публикуются. Логин администратора и пароль задаются
в `.env` (`DJANGO_SUPERUSER_*`), параметры базы — в `POSTGRES_*`. Перед выкладкой
в интернет замените пароль администратора и `DJANGO_SECRET_KEY`.

## Запуск

```powershell
cd "D:\My Projects\Ds proaudio django"
docker compose up -d --build     # первый запуск: сборка + npm install (2–3 минуты)
docker compose ps                # статус
docker compose logs -f web       # логи Django
docker compose logs -f frontend  # логи Nuxt
docker compose down              # остановить (данные сохраняются)
docker compose down -v           # остановить и удалить базу
```

При первом старте контейнер `frontend` сам выполняет `npm install` — это занимает пару минут, дальше зависимости лежат в томе `frontend_node_modules`.

## Проверки

```powershell
# Бэкенд
docker compose exec web pytest -q
docker compose exec web ruff check .

# Фронтенд
docker compose exec frontend npm run test
docker compose exec frontend npm run lint
docker compose exec frontend npm run typecheck

# Браузерная проверка: рендер в headless Edge, ловит ошибки гидратации
powershell -ExecutionPolicy Bypass -File .\scripts\smoke_ui.ps1
```

## Как связаны части

- **SSR-запрос**: Nuxt-сервер обращается к Django по внутреннему адресу `http://web:8000/api/v1` — данные попадают в HTML до отдачи браузеру.
- **Клиентские запросы**: браузер идёт на `/api/v1/...` того же домена, Vite-proxy (в разработке) или Nginx (в продакшене) перенаправляет их в Django.
- **CMS**: Wagtail работает на стороне Django (`/cms/`), редакторы не зависят от фронтенда.

Внутренний хост `web` добавлен в `DJANGO_ALLOWED_HOSTS` — без этого Django отвечает 400 на SSR-запросы.

## Структура

```
Ds proaudio django\
├─ app\                    Django-проект
│  ├─ config\              настройки, urls, wsgi/asgi
│  ├─ api\                 REST API: health, OpenAPI, ViewSet-ы
│  ├─ core\                служебные страницы и команды
│  ├─ templates\           шаблоны Django (техническая страница)
│  ├─ tests\               pytest-тесты
│  ├─ pytest.ini
│  └─ ruff.toml
├─ frontend\               Nuxt 3 (Vue 3, SSR, TypeScript)
│  ├─ pages\               страницы
│  ├─ assets\css\          стили
│  ├─ utils\               утилиты
│  ├─ tests\               Vitest
│  └─ nuxt.config.ts
├─ docker-compose.yml      db, redis, web, frontend, adminer
├─ Dockerfile              образ Django
├─ requirements.txt
├─ .env                    секреты и настройки (не коммитить)
└─ docs\                   ТЗ и инвентаризация макета
```

Код смонтирован в контейнеры: правки в `app\` подхватывает autoreload Django, правки в `frontend\` — HMR Nuxt.

## Полезные команды Django

```powershell
docker compose exec web python manage.py shell
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

## Страницы сайта

| Адрес | Страница |
|---|---|
| `/` | главная: категории каталога |
| `/catalog` | все категории |
| `/catalog/{slug}` | категория: серии, товары, пагинация |
| `/series/{slug}` | серия: модели и категории |
| `/product/{slug}` | карточка: галерея, характеристики, документы |
| `/status` | техническая страница состояния сервисов |

Все страницы рендерятся на сервере (SSR) и получают данные из `/api/v1/`.

## API каталога

| Метод | Адрес | Что отдаёт |
|---|---|---|
| GET | `/api/v1/categories/` | категории с количеством опубликованных товаров |
| GET | `/api/v1/categories/{slug}/` | одна категория |
| GET | `/api/v1/series/?category={slug}` | серии, фильтр по категории |
| GET | `/api/v1/series/{slug}/` | одна серия |
| GET | `/api/v1/products/?category=&series=&search=&ordering=&page=` | список товаров, 20 на страницу |
| GET | `/api/v1/products/{slug}/` | карточка: характеристики, изображения, документы |
| GET | `/api/v1/health/` | состояние БД и кэша |

Поиск (`search`) ищет по названию, артикулу и краткому описанию. Сортировка (`ordering`) —
`name`, `-name`, `sort_order`, `-sort_order`. Полная схема — `/api/docs/`.

## Импорт каталога из макета

Макет `D:\My Projects\ds-proaudio new temp` смонтирован в контейнер только для чтения (`/mockup`).

```powershell
# Посмотреть план без записи в базу
docker compose exec web python manage.py import_catalog --dry-run

# Полный импорт: категории, серии, товары, характеристики, изображения, PDF
docker compose exec web python manage.py import_catalog

# Быстрые варианты
docker compose exec web python manage.py import_catalog --skip-documents
docker compose exec web python manage.py import_catalog --limit 10
```

Импорт идемпотентен: повторный запуск обновляет записи по `slug`/`sku`, не создавая дубли.
Документы скачиваются с `ds-proaudio.ru` в медиатеку Wagtail, общий каталог PDF к товарам не привязывается.


## Что дальше по ТЗ

1. Модели каталога (категории, серии, товары, характеристики) и админка Wagtail.
2. Импорт данных из макета (JSON-LD + `products.json`).
3. Эндпоинты каталога и страницы Nuxt под них.
4. Продакшн-конфигурация: Nginx + Gunicorn + Node SSR, HTTPS, бэкапы.
5. Сквозные тесты Playwright на ключевые сценарии.

## Важно

- `runserver` и `nuxt dev` — только для разработки. Для продакшена будет отдельный compose с Nginx и Gunicorn.
- `.env` содержит пароли и не должен попадать в git.
- Порт 8000 занят? Поменяйте левую часть в `ports` у сервиса `web`.
