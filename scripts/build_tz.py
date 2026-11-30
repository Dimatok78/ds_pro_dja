#!/usr/bin/env python3
"""Генерация технического задания (.docx) для сайта DS PROAUDIO."""

from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(r"D:\My Projects\Ds proaudio django\docs\ТЗ_DS-PROAUDIO_v1.0.docx")

NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x54, 0x96)
GREY = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Times New Roman"

doc = Document()
TABLE_NO = 0


# ---------------------------------------------------------------------------
# Служебные функции оформления
# ---------------------------------------------------------------------------

def set_style_font(style, size=None, bold=None, color=None, italic=None):
    style.font.name = FONT
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    if color is not None:
        style.font.color.rgb = color


def setup_styles():
    normal = doc.styles["Normal"]
    set_style_font(normal, size=11)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing = 1.2
    pf.space_after = Pt(4)

    h1 = doc.styles["Heading 1"]
    set_style_font(h1, size=15, bold=True, color=NAVY)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(8)
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.line_spacing = 1.0

    h2 = doc.styles["Heading 2"]
    set_style_font(h2, size=12.5, bold=True, color=BLUE)
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True
    h2.paragraph_format.line_spacing = 1.0

    h3 = doc.styles["Heading 3"]
    set_style_font(h3, size=11, bold=True, italic=False, color=RGBColor(0x33, 0x33, 0x33))
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True

    bullet = doc.styles["List Bullet"]
    set_style_font(bullet, size=11)
    bullet.paragraph_format.space_after = Pt(2)
    bullet.paragraph_format.line_spacing = 1.15


def setup_toc_styles():
    """Компактные стили оглавления, чтобы оно занимало меньше страниц."""
    for name, size, before, after, bold in (
        ("TOC 1", 10.5, 6, 2, True),
        ("TOC 2", 10, 0, 1, False),
    ):
        try:
            style = doc.styles[name]
        except KeyError:
            style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        set_style_font(style, size=size, bold=bold, color=RGBColor(0x33, 0x33, 0x33))
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.0


def setup_page():
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    return section


def add_field(paragraph, instruction, size=8):
    run = paragraph.add_run()
    run.font.name = FONT
    run.font.size = Pt(size)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instr, separate, text, end):
        run._r.append(node)


def setup_footer(section):
    section.different_first_page_header_footer = True
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.text = ""
    paragraph.paragraph_format.tab_stops.add_tab_stop(Cm(17), WD_TAB_ALIGNMENT.RIGHT)
    run = paragraph.add_run("DS PROAUDIO · Техническое задание · версия 1.0\t")
    run.font.name = FONT
    run.font.size = Pt(8)
    run.font.color.rgb = GREY
    add_field(paragraph, "PAGE", size=8)


def shade(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def H1(text):
    doc.add_heading(text, level=1)


def H2(text):
    doc.add_heading(text, level=2)


def H3(text):
    doc.add_heading(text, level=3)


def P(text, bold=False, italic=False, size=None, color=None,
      align=None, space_before=None, space_after=None, indent=None):
    paragraph = doc.add_paragraph()
    run = paragraph.add_run(text)
    run.font.name = FONT
    run.font.size = Pt(size if size else 11)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    if align is not None:
        paragraph.alignment = align
    if space_before is not None:
        paragraph.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        paragraph.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        paragraph.paragraph_format.left_indent = Cm(indent)
    return paragraph


def B(text):
    paragraph = doc.add_paragraph(text, style="List Bullet")
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(2)
    for run in paragraph.runs:
        run.font.name = FONT
        run.font.size = Pt(11)
    return paragraph


def NUM(number, text):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.left_indent = Cm(0.9)
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run(f"{number}. {text}")
    run.font.name = FONT
    run.font.size = Pt(11)
    return paragraph


def table(headers, rows, widths, caption=None, fs=9.5, center_cols=()):
    global TABLE_NO
    if caption:
        TABLE_NO += 1
        caption_paragraph = doc.add_paragraph()
        caption_run = caption_paragraph.add_run(f"Таблица {TABLE_NO} — {caption}")
        caption_run.font.name = FONT
        caption_run.font.size = Pt(9)
        caption_run.italic = True
        caption_run.font.color.rgb = GREY
        caption_paragraph.paragraph_format.space_before = Pt(8)
        caption_paragraph.paragraph_format.space_after = Pt(3)
        caption_paragraph.paragraph_format.keep_with_next = True

    table_obj = doc.add_table(rows=1, cols=len(headers))
    table_obj.style = "Table Grid"
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_obj.autofit = False

    tbl_pr = table_obj._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl_pr.append(layout)

    for index, width in enumerate(widths):
        table_obj.columns[index].width = Cm(width)

    header_row = table_obj.rows[0]
    tr_pr = header_row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))

    for index, title in enumerate(headers):
        cell = header_row.cells[index]
        cell.width = Cm(widths[index])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        shade(cell, "1F3864")
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run(title)
        run.font.name = FONT
        run.font.size = Pt(fs)
        run.bold = True
        run.font.color.rgb = WHITE

    for row_index, row in enumerate(rows):
        cells = table_obj.add_row().cells
        for col_index, value in enumerate(row):
            cell = cells[col_index]
            cell.width = Cm(widths[col_index])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if row_index % 2 == 1:
                shade(cell, "F2F4F8")
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.0
            if col_index in center_cols:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(str(value))
            run.font.name = FONT
            run.font.size = Pt(fs)

    # Строка не разрывается между страницами, шапка не остаётся одна внизу.
    for data_row in table_obj.rows:
        row_pr = data_row._tr.get_or_add_trPr()
        row_pr.append(OxmlElement("w:cantSplit"))

    for cell in header_row.cells:
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.keep_with_next = True

    # Небольшие таблицы стараемся не разрывать между страницами.
    if len(rows) <= 8:
        for data_row in table_obj.rows[1:-1]:
            for cell in data_row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.keep_with_next = True

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 1.0
    spacer.add_run("").font.size = Pt(2)


def page_break():
    doc.add_page_break()


def hrule(color="1F3864"):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)
    p_pr.append(borders)


# ---------------------------------------------------------------------------
# Титул, сведения о документе, содержание
# ---------------------------------------------------------------------------

def title_page():
    P("DS PROAUDIO", size=12, color=GREY, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=90)
    hrule()

    P("ТЕХНИЧЕСКОЕ ЗАДАНИЕ", size=30, bold=True, color=NAVY,
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=90, space_after=6)
    P("на разработку корпоративного сайта", size=16, color=RGBColor(0x33, 0x33, 0x33),
      align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)
    P("ds-proaudio.ru", size=14, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=140)

    P("Версия 1.0", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    P("30 ноября 2026 г.", size=11, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=120)

    P("Документ подготовлен на основании утверждённого HTML-макета (383 страницы) "
      "и результатов инвентаризации макета.",
      size=9, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True)


def document_info():
    P("Сведения о документе", bold=True, size=13, color=NAVY, space_after=8)
    table(
        ("Параметр", "Значение"),
        [
            ("Наименование", "Техническое задание на разработку корпоративного сайта DS PROAUDIO"),
            ("Шифр документа", "ТЗ-DSPA-2026-01"),
            ("Версия", "1.0"),
            ("Статус", "На согласовании"),
            ("Дата", "30.11.2026"),
            ("Заказчик", "DS PROAUDIO"),
            ("Исполнитель", "определяется договором"),
            ("Основание", "HTML-макет сайта (383 страницы), инвентаризация docs/inventory.md"),
        ],
        (4.5, 12.5),
        caption="Общие сведения о документе",
    )

    P("История изменений", bold=True, size=12, color=NAVY, space_before=10, space_after=6)
    table(
        ("Версия", "Дата", "Автор", "Изменения"),
        [("1.0", "30.11.2026", "—", "Первая редакция")],
        (2.2, 3.2, 3.6, 8.0),
    )

    P("Лист согласования", bold=True, size=12, color=NAVY, space_before=10, space_after=6)
    table(
        ("Сторона", "Должность", "ФИО", "Подпись", "Дата"),
        [
            ("Заказчик", "", "", "", ""),
            ("Исполнитель", "", "", "", ""),
        ],
        (3.2, 4.4, 4.4, 3.0, 2.0),
    )


def toc_page():
    paragraph = doc.add_paragraph()
    run = paragraph.add_run("Содержание")
    run.bold = True
    run.font.name = FONT
    run.font.size = Pt(15)
    run.font.color.rgb = NAVY
    paragraph.paragraph_format.space_after = Pt(12)

    field_paragraph = doc.add_paragraph()
    begin_run = field_paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = ' TOC \\o "1-2" \\h \\z \\u '
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    for node in (begin, instr, separate):
        begin_run._r.append(node)

    hint = field_paragraph.add_run(
        "Оглавление обновится при открытии документа в Word "
        "(правый клик по оглавлению → «Обновить поле»)."
    )
    hint.font.name = FONT
    hint.font.size = Pt(9)
    hint.italic = True
    hint.font.color.rgb = GREY

    end_run = field_paragraph.add_run()
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    end_run._r.append(end)


# ---------------------------------------------------------------------------
# Разделы 1–4
# ---------------------------------------------------------------------------

def part1():
    H1("1. Общие сведения")

    H2("1.1. Наименование и основание для разработки")
    P("Полное наименование проекта — «Корпоративный сайт DS PROAUDIO» (далее — Сайт). "
      "Предмет разработки — перевод утверждённого HTML-макета на управляемую платформу "
      "с сохранением дизайна, структуры и поисковых позиций.")
    P("Основанием для разработки является действующий макет: 383 HTML-страницы "
      "(196 на русском языке и 187 на английском), каталог из 161 позиции, "
      "91 карточка товара с машиночитаемой разметкой schema.org Product "
      "и обработчик форм api/lead.php. Полная инвентаризация макета приведена "
      "в приложении А и в файле docs/inventory.md.")

    H2("1.2. Участники проекта")
    table(
        ("Роль", "Организация", "Зона ответственности"),
        [
            ("Заказчик", "DS PROAUDIO", "приёмка результата, предоставление контента и доступов, "
                                        "хостинг, домен, политика обработки персональных данных"),
            ("Исполнитель", "определяется договором", "проектирование, разработка, импорт данных, "
                                                      "развёртывание, документация, обучение"),
            ("Куратор проекта", "назначается заказчиком", "согласование решений, приоритетов и сроков"),
        ],
        (3.6, 4.6, 8.8),
        caption="Участники проекта",
    )

    H2("1.3. Статус документа")
    P("Документ имеет версию 1.0 и статус «На согласовании». После подписания сторонами "
      "изменение объёма работ оформляется дополнительным соглашением. Оценки сроков "
      "в разделе 11 являются предварительными и уточняются по итогам этапа 1.")

    H2("1.4. Термины и сокращения")
    table(
        ("Термин", "Расшифровка"),
        [
            ("ТЗ", "техническое задание"),
            ("CMS", "система управления контентом (content management system)"),
            ("ПДн", "персональные данные"),
            ("SEO", "поисковая оптимизация"),
            ("ЧПУ", "человекопонятный URL"),
            ("SPA", "одностраничное приложение (single page application)"),
            ("SSR", "серверный рендеринг HTML"),
            ("LCP, CLS, INP", "метрики Core Web Vitals: скорость отрисовки, сдвиг вёрстки, отзывчивость"),
            ("SLA", "соглашение об уровне сервиса"),
            ("CI/CD", "непрерывная интеграция и доставка"),
            ("MVP", "минимально жизнеспособный продукт"),
        ],
        (4.2, 12.8),
        caption="Термины и сокращения",
    )

    H1("2. Назначение и цели")

    H2("2.1. Назначение сайта")
    P("Сайт — главный публичный канал компании: презентация продукции, демонстрация "
      "компетенций в отраслях, генерация заявок и поддержка дилерской сети.")
    P("Ключевое отличие от текущего состояния: контент перестаёт быть «зашитым» в HTML. "
      "Редактор меняет тексты, товары, кейсы и меню через браузер — без разработчика "
      "и без выкладки файлов на хостинг.")

    H2("2.2. Цели проекта")
    B("снизить стоимость и время правок: публикация материала за минуты вместо переверстки;")
    B("увеличить число заявок за счёт управляемых CTA, форм и посадочных страниц;")
    B("сохранить и усилить SEO: ЧПУ, микроразметка, скорость, корректные редиректы;")
    B("поддерживать двуязычную версию (RU/EN) для экспортных рынков;")
    B("дать дилерам актуальный каталог с документацией и возможностью запроса.")

    H2("2.3. Целевые аудитории")
    table(
        ("Аудитория", "Что ищет на сайте"),
        [
            ("Проектировщики и интеграторы", "характеристики, документы, подбор оборудования, 3D-модели"),
            ("Дилеры и дистрибьюторы", "каталог, условия работы, маркетинговые материалы"),
            ("Конечные заказчики (площадки)", "кейсы, отраслевые решения, отзывы, контакты"),
            ("Отраслевые специалисты", "технологии, статьи, семинары, инженерные материалы"),
        ],
        (6.0, 11.0),
        caption="Целевые аудитории",
    )

    H2("2.4. Метрики успеха")
    table(
        ("Показатель", "Целевое значение через 12 месяцев"),
        [
            ("Количество заявок с сайта", "рост на 30% к базовому периоду"),
            ("Доля органического трафика", "не менее 55%"),
            ("Среднее время публикации материала", "не более 1 часа"),
            ("Core Web Vitals на мобильных", "LCP ≤ 2,5 с, CLS ≤ 0,1"),
            ("Доступность сайта", "не ниже 99,5% в месяц"),
        ],
        (7.0, 10.0),
        caption="Метрики успеха",
    )

    H1("3. Границы проекта")

    H2("3.1. Что входит в работы")
    B("проектирование модели данных, схемы URL и карты редиректов;")
    B("разработка приложения на Django и PostgreSQL, настройка CMS Wagtail;")
    B("перенос дизайна макета в адаптивные Vue-компоненты, включая состояния и анимации;")
    B("импорт каталога, товаров, изображений и текстового контента из макета;")
    B("формы заявок с сохранением в базе и уведомлениями на почту;")
    B("поиск, мультиязычность, SEO-инструменты, управление редиректами;")
    B("развёртывание на сервере, настройка HTTPS, резервного копирования и мониторинга;")
    B("документация, обучение редакторов и администраторов.")

    H2("3.2. Что не входит в работы")
    B("разработка нового дизайна — используется утверждённый макет, изменения оформляются отдельно;")
    B("написание текстов, фото- и видеосъёмка, переводы на английский язык;")
    B("интернет-магазин: корзина, оплата, личный кабинет, интеграция с 1С и ERP;")
    B("мобильные приложения;")
    B("поддержка после гарантийного периода — отдельный договор.")

    H2("3.3. Допущения")
    B("макет считается финальным; правки вёрстки после согласования этапа 1 оцениваются отдельно;")
    B("заказчик предоставляет контент, доступы к домену, хостингу и корпоративной почте;")
    B("хостинг размещается на территории Российской Федерации в соответствии с 152-ФЗ;")
    B("фото, видео, шрифты и 3D-модели переданы с правами на публикацию.")

    H1("4. Архитектура и стек")

    H2("4.1. Логическая архитектура")
    P("Система состоит из двух приложений: серверное API на Django и клиентское "
      "приложение на Vue 3, которое рендерится на сервере (Nuxt 3, SSR). "
      "Обе части работают на одном домене и развёртываются одним Docker Compose.")
    B("Django отвечает за данные, бизнес-логику, административную часть и REST API;")
    B("Nuxt 3 отдаёт готовый HTML для поисковых роботов и гидрирует его в Vue-приложение;")
    B("обмен данными — по REST API с версионированием, контракт описан в OpenAPI 3;")
    B("фоновые задачи (уведомления, импорт, конвертация изображений) выполняются "
      "management-командами, при необходимости — через очередь Redis/Celery;")
    B("статика и медиа отдаются Nginx с длительным кэшированием.")

    H2("4.2. Технологический стек")
    table(
        ("Слой", "Технология", "Обоснование"),
        [
            ("Backend", "Python 3.13, Django 5.2 LTS", "зрелый фреймворк с поддержкой до 2028 года"),
            ("API", "Django REST Framework, drf-spectacular", "контракт OpenAPI, версионирование, валидация"),
            ("CMS", "Wagtail 7.4 LTS", "древовидные страницы, визуальный редактор, версии, предпросмотр"),
            ("Frontend", "Vue 3, Nuxt 3 (SSR), TypeScript", "компонентный интерфейс и серверный рендеринг для SEO"),
            ("Сборка", "Vite, Node.js 22 LTS", "быстрая сборка, единый пайплайн с Django"),
            ("Состояние", "Pinia", "предсказуемое управление состоянием приложения"),
            ("База данных", "PostgreSQL 17", "надёжность, JSONB для характеристик, полнотекстовый поиск"),
            ("Стили", "CSS макета, scoped-стили компонентов", "сохраняется существующая вёрстка"),
            ("Изображения", "Pillow, WebP", "конвертация и ресайз при загрузке"),
            ("Поиск", "PostgreSQL FTS, pg_trgm", "не требует внешнего сервиса"),
            ("Контейнеры", "Docker, Docker Compose", "воспроизводимость окружений dev и prod"),
            ("Веб-сервер", "Nginx, Gunicorn, Node SSR", "маршрутизация статики, API и SSR"),
            ("Кэш и очереди", "Redis (опционально)", "кэш ответов API, фоновые задачи"),
        ],
        (3.4, 6.0, 7.6),
        caption="Технологический стек",
    )

    H2("4.3. Почему Vue и как сохраняется SEO")
    P("Vue выбран как единый фронтенд-фреймворк. Чтобы решение не стоило поискового "
      "трафика, публичные страницы рендерятся на сервере: робот получает готовый HTML "
      "с заголовками, метатегами и микроразметкой, а браузер после загрузки гидрирует "
      "приложение.")
    B("SSR формирует полный HTML для всех 383 страниц, включая каталог и карточки товаров;")
    B("title, description, canonical и hreflang приходят в исходном HTML, а не добавляются скриптом;")
    B("тяжёлые интерактивные блоки (3D-шоурум, конфигураторы) загружаются лениво и не блокируют рендеринг;")
    B("серверный и клиентский рендеринг используют одни и те же Vue-компоненты.")
    P("Чистое SPA без серверного рендеринга отклонено: при 383 страницах и ставке "
      "на органический трафик оно создаёт риск потери индексации и не позволяет "
      "выполнить требования раздела 6.12.")

    H2("4.4. Окружения")
    table(
        ("Окружение", "Размещение", "Назначение"),
        [
            ("dev", "локально, Docker Compose", "разработка и отладка"),
            ("stage", "отдельный сервер или поддомен", "приёмка, обучение, проверка миграций"),
            ("prod", "боевой сервер", "публичный сайт"),
        ],
        (3.2, 6.6, 7.2),
        caption="Окружения",
    )

    H2("4.5. Требования к коду")
    B("Python 3.13, соблюдение PEP 8, линтер ruff;")
    B("изменение схемы базы только через миграции Django, ручные правки запрещены;")
    B("тесты pytest-django на ключевые сценарии: каталог, формы, поиск, права доступа;")
    B("настройки через переменные окружения, секреты не хранятся в репозитории;")
    B("версии зависимостей зафиксированы в requirements.txt;")
    B("фронтенд на TypeScript, линтер ESLint, форматирование Prettier;")
    B("компонентные тесты Vitest и сквозные сценарии Playwright для ключевых страниц;")
    B("типы API генерируются из OpenAPI-схемы, ручное дублирование запрещено;")
    B("README, .env.example, инструкции редактора и администратора.")

    H2("4.6. Взаимодействие фронтенда и бэкенда")
    P("Обмен данными — REST API по адресу /api/v1/. Контракт описывается в OpenAPI 3 "
      "и генерируется из кода; фронтенд использует сгенерированные типы.")
    B("ресурсы API: каталог, товары, категории, серии, страницы, отрасли, проекты, "
      "технологии, статьи, поиск, меню, заявки;")
    B("пагинация, фильтры и сортировка через query-параметры, единый формат ответа;")
    B("кэширование ответов: ETag и Cache-Control, инвалидация при публикации;")
    B("локализация: язык передаётся префиксом /en/api/... либо параметром lang;")
    B("ошибки в формате problem+json с кодами и перечнем полей;")
    B("ограничение частоты: 60 запросов в минуту с одного IP для анонимных клиентов;")
    B("формы отправляются методом POST с CSRF-токеном, ответ — 201 или 400 с ошибками полей.")


# ---------------------------------------------------------------------------
# Разделы 5–8
# ---------------------------------------------------------------------------

def part2():
    H1("5. Роли пользователей")

    H2("5.1. Матрица ролей")
    table(
        ("Роль", "Права"),
        [
            ("Гость", "просмотр опубликованных страниц, поиск, отправка форм"),
            ("Редактор контента", "страницы, статьи, технологии, кейсы, медиатека, публикация"),
            ("Менеджер каталога", "товары, категории, серии, характеристики, документы, изображения"),
            ("Администратор", "пользователи и роли, заявки, настройки, редиректы, SEO"),
            ("Разработчик", "доступ к серверу и репозиторию, миграции, логи"),
        ],
        (4.2, 12.8),
        caption="Роли пользователей",
    )

    H2("5.2. Аутентификация")
    P("Вход по логину и паролю. Пароли хранятся в виде хеша Argon2, минимальная длина — "
      "10 символов. Для администраторов предусмотрена двухфакторная аутентификация (TOTP). "
      "Сессия живёт 14 дней, cookie защищены флагами Secure и HttpOnly. "
      "Доступ к административной части может ограничиваться по IP-адресам.")

    H1("6. Функциональные требования")

    H2("6.1. Структура сайта")
    P("Структура повторяет макет. Ниже — разделы и объём страниц; полный перечень "
      "приведён в приложении А.")
    table(
        ("Раздел", "URL", "Страниц", "Содержание"),
        [
            ("Главная", "/", "1", "постер-видео, ключевые разделы, каталог, кейсы, CTA"),
            ("Каталог", "/catalog/", "12", "11 категорий, 24 серии"),
            ("Карточки товаров", "/catalog/<категория>/<slug>/", "91", "характеристики, галерея, документы"),
            ("Технологии", "/technologies/", "10", "инженерные статьи с иллюстрациями"),
            ("Отрасли", "/industries/", "33", "6 отраслей и 27 подстраниц-сценариев"),
            ("Аренда", "/rental/", "4", "комплекты оборудования, заявка на аренду"),
            ("Компания", "/company/", "22", "о компании, производство, шоурум, контакты"),
            ("Блог", "/blog/", "2", "список и карточка материала"),
            ("Служебные", "/", "3", "404, политика ПДн, согласие"),
            ("Английская версия", "/en/...", "187", "полный дубль структуры"),
        ],
        (3.4, 5.6, 2.0, 6.0),
        caption="Структура сайта",
        center_cols=(2,),
    )
    P("Девять файлов макета (варианты карточек, прототипы меню, Main.dc.html) являются "
      "рабочими черновиками дизайнера и в сайт не переносятся.")

    H2("6.2. Главная страница")
    P("Сохраняет композицию макета: постер с видео, ключевые разделы, избранные товары, "
      "отраслевые решения, кейсы, последние материалы, блок контактов. Все блоки "
      "управляются из CMS: порядок, видимость и содержимое. Видео загружается лениво "
      "и заменяется постером на мобильных и при экономии трафика.")

    H2("6.3. Каталог продукции")

    H3("6.3.1. Категории и серии")
    P("11 категорий: линейные массивы, массивы постоянной направленности, звуковые колонны, "
      "сценические мониторы, компактные комплекты, точечные источники звука, акустика "
      "для аудиторий, реестровое оборудование, всепогодные системы, усилители мощности, "
      "аксессуары. Каждая категория содержит описание, список серий и товаров, SEO-текст.")
    P("Страница серии содержит описание, преимущества, товары серии, связанные кейсы "
      "и призыв к действию.")

    H3("6.3.2. Карточка товара")
    P("Карточка должна содержать:")
    B("название, артикул (SKU), категорию и серию;")
    B("краткое описание для листингов и метатегов и полное описание в rich text;")
    B("таблицу характеристик с группами: акустические, электрические, механические;")
    B("галерею изображений с alt и сортировкой;")
    B("документы: даташит, руководство, сертификат (PDF);")
    B("связанные товары и аксессуары;")
    B("кнопки «Запросить предложение» и «Скачать даташит»;")
    B("микроразметку Product: name, sku, description, image, brand;")
    B("хлебные крошки с разметкой BreadcrumbList.")
    P("Товар может входить в несколько категорий (связь многие-ко-многим): в каталоге "
      "161 позиция при 88 уникальных артикулах, дубли объединяются при импорте.")

    H2("6.4. Технологии")
    P("Десять инженерных материалов: текст с иллюстрациями, схемами и перелинковкой "
      "на товары. Материалы редактируются в CMS, поддерживают вставку изображений, "
      "видео и таблиц.")

    H2("6.5. Отрасли и проекты")
    P("Шесть отраслей: корпоративный сектор, HoReCa, образование, развлечения, спорт, "
      "культура и религия. Внутри — подстраницы сценариев (банкеты, конференции, "
      "стадионы, храмы и другие).")
    P("Кейс (проект) содержит название, отрасль, год, локацию, описание, галерею "
      "и использованное оборудование со связью с карточками товаров.")

    H2("6.6. Аренда")
    P("Четыре страницы комплектов оборудования для мероприятий. Предусмотрена форма "
      "заявки на аренду с указанием дат и площадки. Онлайн-календарь занятости "
      "в объём работ не входит.")

    H2("6.7. Раздел «Компания»")
    P("Двадцать две страницы: о компании, история, философия, производство, шоурум, "
      "команда, клиенты, отзывы, семинары, портфолио, где купить, поддержка, гарантия, "
      "доставка, документы, цены, контакты, политика обработки персональных данных. "
      "Все страницы публичные и редактируются в CMS.")

    H2("6.8. Блог")
    P("Список материалов с пагинацией, карточка материала, теги, публикация "
      "по расписанию. Предусмотрен RSS-канал (опционально).")

    H2("6.9. Формы и заявки")
    P("Единый механизм заявок для всех форм сайта. В макете 185 страниц содержат "
      "форму dsf-ask; в новой системе это одна модель заявки и один обработчик.")
    P("Отправка выполняется методом POST на /api/v1/leads/ с JSON-телом: сервер "
      "валидирует данные, сохраняет заявку и возвращает 201 либо 400 с перечнем "
      "ошибок по полям.")
    P("Поля формы: имя (обязательно), телефон (обязательно, с маской), email, "
      "организация или город, комментарий, согласие на обработку персональных данных "
      "(обязательно). Скрыто передаются URL страницы, referrer и UTM-метки.")
    B("антиспам: honeypot-поле, ограничение 5 отправок в минуту с одного IP, "
      "SmartCaptcha при подозрительной активности;")
    B("уведомление на настраиваемый список адресов по шаблону;")
    B("хранение в базе, статусы «новая», «в работе», «закрыта», экспорт в CSV;")
    B("защита от дублей: одинаковая заявка в течение 10 минут не создаётся повторно;")
    B("срок хранения заявок — 12 месяцев.")

    H2("6.10. Поиск")
    P("Полнотекстовый поиск по товарам, страницам, статьям и технологиям. "
      "Используется PostgreSQL FTS с конфигурациями russian и english, "
      "pg_trgm — для устойчивости к опечаткам. Минимальная длина запроса — 3 символа, "
      "выдача — 20 результатов на страницу с подсветкой совпадений. Поиск по артикулу "
      "работает отдельно и точно.")

    H2("6.11. Мультиязычность")
    P("Русский язык — основной, английский доступен по префиксу /en/. Переводы полей "
      "контента реализуются через django-modeltranslation. Переключатель языка сохраняет "
      "текущую страницу. Для каждой страницы формируются hreflang ru, en и x-default. "
      "При отсутствии перевода показывается русская версия с пометкой.")

    H2("6.12. SEO-требования")
    P("SEO рассматривается как обязательное требование, а не как побочный эффект выбранного "
      "фреймворка. Серверный рендеринг создаёт технический фундамент, остальное обеспечивается "
      "настройкой, структурой и контентом. Ниже перечислены проверяемые требования.")

    H3("6.12.1. Техническая база индексации")
    B("все публичные страницы рендерятся на сервере: в исходном HTML присутствуют текст, "
      "заголовки, ссылки, метатеги и микроразметка;")
    B("ключевой контент не выводится исключительно на клиенте — без ClientOnly и отложенной отрисовки;")
    B("коды ответов: 200 для существующих страниц, 404 для отсутствующих, 301 для старых адресов;")
    B("для всех 383 старых URL формируется карта редиректов, ни один не отдаёт 404;")
    B("единая политика слэшей и регистра, http и www перенаправляются на https без www;")
    B("у каждой страницы один canonical; параметры сортировки и UTM не создают дублей;")
    B("страницы пагинации имеют собственные title и canonical с номером страницы.")

    H3("6.12.2. Метаданные и микроразметка")
    B("уникальные title (до 70 символов) и description (до 160 символов) для каждой страницы, "
      "редактируемые в CMS с автогенерацией по шаблону;")
    B("Open Graph и Twitter Card, изображение превью 1200×630;")
    B("JSON-LD: Organization и WebSite на всех страницах, Product в карточках товара, "
      "BreadcrumbList в каталоге, Article в блоге, FAQPage на страницах с вопросами;")
    B("один h1 на страницу, корректная иерархия h2–h3, осмысленные alt у изображений;")
    B("разметка проходит валидацию Rich Results Test и Schema.org Validator.")

    H3("6.12.3. Мультиязычность и региональность")
    B("русская версия — основная, английская — по префиксу /en/;")
    B("взаимные hreflang ru, en и x-default на каждой странице;")
    B("разные title, description и контент для языковых версий, без машинного дубля;")
    B("атрибут lang у html соответствует языку страницы.")

    H3("6.12.4. Скорость и Core Web Vitals")
    B("LCP ≤ 2,5 с, CLS ≤ 0,1, INP ≤ 200 мс — методика замера в разделе 8.5;")
    B("критический CSS встраивается, шрифты подключаются с display: swap и preload;")
    B("изображения в WebP или AVIF с srcset и ленивой загрузкой, размеры заданы заранее;")
    B("SSR-ответы кэшируются на уровне маршрутов, тяжёлые блоки не блокируют первый рендер.")

    H3("6.12.5. Индексирование и служебные разделы")
    B("sitemap.xml включает товары, категории, серии, страницы, статьи и кейсы, "
      "с датой последнего изменения;")
    B("robots.txt не закрывает контентные разделы и указывает на sitemap;")
    B("от индексации закрыты: административная часть, API, страницы поиска, "
      "результаты фильтров и служебные страницы «спасибо»;")
    B("sitemap и robots формируются Django и отдаются без участия клиентского JavaScript;")
    B("контроль view-source: title, description, canonical и JSON-LD видны без выполнения скриптов.")

    H3("6.12.6. Мониторинг и отчётность")
    B("подключение Яндекс.Вебмастера и Google Search Console с подтверждением прав;")
    B("ежемесячный отчёт: проиндексированные страницы, ошибки обхода, запросы, позиции, скорость;")
    B("контроль ошибок 404 и 5xx, всплесков и падений трафика после релиза;")
    B("повторный SEO-аудит через 4 и 12 недель после запуска.")

    table(
        ("Требование", "Способ проверки"),
        [
            ("HTML содержит контент без выполнения JS", "view-source, просмотр с отключённым JavaScript"),
            ("Уникальные title и description", "обход сайта краулером, отчёт о дублях"),
            ("Корректные canonical и hreflang", "Screaming Frog, выборочная ручная проверка"),
            ("Коды 200/301/404 для всех URL", "обход 383 адресов, сверка с картой редиректов"),
            ("Валидная микроразметка", "Rich Results Test, Schema.org Validator"),
            ("Полный и валидный sitemap.xml", "сверка с базой, отчёт в Яндекс.Вебмастере"),
            ("robots.txt не блокирует нужное", "проверка директив и статусов обхода"),
            ("Core Web Vitals в норме", "PageSpeed Insights, данные CrUX"),
            ("Страницы проиндексированы", "Яндекс.Вебмастер и Search Console через 4 недели"),
        ],
        (8.0, 9.0),
        caption="Проверка SEO-требований",
        fs=9,
    )

    H2("6.13. Медиафайлы")
    P("Загрузка через медиатеку, лимит 20 МБ на файл, автоматическая конвертация в WebP "
      "и ресайз до 320, 640, 1280 и 1920 px. Alt обязателен для изображений контента. "
      "Видео — mp4 и webm с постером и ленивой загрузкой; допускается внешний видеохостинг.")

    H2("6.14. Администрирование и CMS")
    B("древовидная структура страниц, создание разделов без разработчика;")
    B("блочный редактор: текст, галерея, видео, CTA, таблица, FAQ, карточки, цитата;")
    B("черновик, предпросмотр, публикация по расписанию, история версий и откат;")
    B("медиатека с поиском и повторным использованием файлов;")
    B("SEO-панель на каждой странице;")
    B("управление меню и футером;")
    B("управление редиректами;")
    B("разграничение прав по ролям из раздела 5.")

    H2("6.15. Интеграции и аналитика")
    P("SMTP для отправки писем, Яндекс.Метрика с целями на отправку форм, cookie-баннер "
      "с отложенным согласием. Опционально — webhook в CRM и выгрузка заявок по API.")

    H2("6.16. Служебные страницы")
    P("Страницы 404 и 500 в дизайне сайта, страница политики обработки персональных данных, "
      "страница согласия, карта сайта для пользователя.")

    H1("7. Требования к данным")

    H2("7.1. Состав данных")
    table(
        ("Тип данных", "Объём", "Источник"),
        [
            ("Страницы", "около 190", "HTML макета"),
            ("Товары", "91 карточка, 161 позиция", "JSON-LD и products.json"),
            ("Категории", "11", "products.json"),
            ("Серии", "24", "products.json"),
            ("Изображения", "около 500", "assets макета"),
            ("Документы", "по наличию", "макет"),
            ("Заявки", "по мере поступления", "формы сайта"),
        ],
        (4.6, 6.4, 6.0),
        caption="Состав данных",
    )

    H2("7.2. Модель данных")
    table(
        ("Сущность", "Ключевые поля", "Связи"),
        [
            ("Категория", "название, slug, описание, порядок, SEO-поля", "1—N серии; M—N товары"),
            ("Серия", "название, slug, категория, описание, порядок, SEO-поля", "N—1 категория; 1—N товары"),
            ("Товар", "название, slug, SKU, категория, серия, описания, статус, SEO-поля",
             "M—N категории; 1—N изображения, документы, характеристики"),
            ("Характеристика", "товар, группа, название, значение, единица, порядок", "N—1 товар"),
            ("Изображение товара", "товар, файл, alt, порядок", "N—1 товар"),
            ("Документ товара", "товар, название, файл, тип", "N—1 товар"),
            ("Отрасль", "название, slug, описание, обложка, SEO-поля", "1—N проекты"),
            ("Проект (кейс)", "название, slug, отрасль, год, локация, описание, галерея", "M—N товары"),
            ("Технология", "заголовок, slug, аннотация, текст, обложка, SEO-поля", "—"),
            ("Статья блога", "заголовок, slug, дата, аннотация, текст, обложка, теги", "—"),
            ("Страница", "заголовок, slug, содержимое, шаблон, SEO-поля, публикация", "дерево"),
            ("Заявка", "имя, телефон, email, комментарий, форма, источник, UTM, статус, дата", "—"),
            ("Редирект", "старый путь, новый путь, код ответа", "—"),
            ("Медиафайл", "файл, название, alt, размеры", "—"),
        ],
        (3.4, 7.4, 6.2),
        caption="Основные сущности и связи",
    )

    H2("7.3. Импорт данных из макета")
    B("источники: products.json (дерево каталога), JSON-LD Product (91 карточка), HTML-тексты страниц;")
    B("дедупликация по SKU, объединение дублей, связи многие-ко-многим для категорий;")
    B("изображения переносятся с конвертацией в WebP и осмысленными именами файлов;")
    B("идемпотентность: повторный запуск обновляет записи, не создавая дубли;")
    B("отчёт импорта: создано, обновлено, пропущено, ошибки с указанием источника;")
    B("контент, отсутствующий в макете, помечается как «требует текста» и не выдумывается.")

    H2("7.4. URL и редиректы")
    P("Сохраняются существующие адреса (например, p-cx-112.html) либо вводится новая "
      "схема с обязательной картой 301-редиректов. Ни один проиндексированный URL "
      "не должен отдавать 404. Карта редиректов хранится в базе и редактируется "
      "в административной части.")

    H2("7.5. Резервное копирование")
    P("Ежедневно в 02:00 по московскому времени создаётся дамп PostgreSQL и копия "
      "медиафайлов. Хранение — 14 дней, дополнительная копия в S3-совместимом хранилище. "
      "Восстановление проверяется не реже раза в квартал на stage.")

    H2("7.6. Персональные данные")
    P("Состав обрабатываемых данных: имя, телефон, email, организация, комментарий, "
      "IP-адрес, UTM-метки. Срок хранения — 12 месяцев. Удаление по запросу субъекта "
      "персональных данных. Обработка — на серверах, расположенных в Российской Федерации.")

    H1("8. Требования к интерфейсу")

    H2("8.1. Соответствие макету")
    P("Вёрстка повторяет макет на разрешении 1440 px с точностью ±2 px по ключевым "
      "блокам. Шрифты, цвета, отступы, состояния hover и focus сохраняются. "
      "Отступления от макета согласуются письменно.")

    H2("8.2. Адаптивность и браузеры")
    table(
        ("Устройства", "Ширина", "Поведение"),
        [
            ("Мобильные", "360–767 px", "одна колонка, мобильное меню, крупные зоны нажатия"),
            ("Планшеты", "768–1023 px", "две колонки, упрощённые декоративные эффекты"),
            ("Ноутбуки", "1024–1439 px", "сетка макета"),
            ("Десктоп", "1440 px и шире", "масштабирование как в макете"),
        ],
        (3.6, 4.0, 9.4),
        caption="Контрольные разрешения",
    )
    P("Поддерживаются Chrome, Edge, Safari и Firefox последних двух версий, "
      "iOS Safari 15+, Android Chrome. Проверка выполняется на реальных устройствах: "
      "iPhone и Android среднего сегмента.")

    H2("8.3. Доступность")
    B("контраст текста не ниже 4.5:1;")
    B("alt для содержательных изображений, aria-атрибуты для меню и форм;")
    B("управление с клавиатуры, видимый focus;")
    B("отсутствие мигающих элементов и автовоспроизведения со звуком.")

    H2("8.4. Анимации и медиа")
    P("Анимации не блокируют контент и отключаются при prefers-reduced-motion. "
      "Видео имеет постер и грузится отложенно. 3D-шоурум на three.js сохраняется, "
      "но с fallback-изображением и ограничением загрузки на слабых устройствах.")

    H2("8.5. Производительность фронтенда")
    table(
        ("Метрика", "Целевое значение", "Где измеряется"),
        [
            ("LCP", "≤ 2,5 с", "главная и карточка товара на 4G"),
            ("CLS", "≤ 0,1", "все типы страниц"),
            ("INP", "≤ 200 мс", "все типы страниц"),
            ("Вес главной", "≤ 3 МБ без видео", "первая загрузка"),
            ("JavaScript главной", "≤ 350 КБ gzip", "первая загрузка"),
            ("TTFB", "≤ 500 мс", "кэшируемые страницы"),
        ],
        (3.4, 5.0, 8.6),
        caption="Целевые показатели производительности",
    )


# ---------------------------------------------------------------------------
# Разделы 9–14 и приложение
# ---------------------------------------------------------------------------

def part3():
    H1("9. Нефункциональные требования")

    H2("9.1. Нагрузка")
    P("Расчётная нагрузка: до 5 000 посещений в сутки, 100 одновременно работающих "
      "пользователей, пик до 300 в течение часа при публикации или рассылке. "
      "Время ответа сервера — не более 300 мс на 95-м перцентиле для кэшируемых страниц.")

    H2("9.2. Доступность и восстановление")
    P("Доступность — не ниже 99,5% в месяц. RTO (время восстановления) — 4 часа, "
      "RPO (допустимая потеря данных) — 24 часа. Плановые работы проводятся в ночное "
      "время с предварительным уведомлением.")

    H2("9.3. Безопасность")
    B("HTTPS обязателен, HSTS, TLS 1.2 и выше;")
    B("пароли — Argon2, минимальная длина 10 символов;")
    B("двухфакторная аутентификация для администраторов;")
    B("защита форм: CSRF-токены, ограничение частоты, капча;")
    B("ORM исключает SQL-инъекции, экранирование шаблонов — XSS;")
    B("API защищено ограничением частоты, строгой валидацией входных данных и CORS только для доверенных доменов;")
    B("обновление зависимостей и операционной системы не реже раза в квартал;")
    B("логи доступа хранятся 30 дней, действия в административной части аудируются.")

    H2("9.4. Соответствие 152-ФЗ")
    B("серверы размещаются на территории Российской Федерации;")
    B("перед отправкой формы требуется согласие на обработку персональных данных;")
    B("публикуются политика обработки ПДн и страница согласия;")
    B("состав обрабатываемых данных минимизирован;")
    B("уведомление Роскомнадзора подаёт заказчик, исполнитель готовит необходимые материалы.")

    H2("9.5. Логирование и мониторинг")
    P("Мониторинг доступности с оповещениями, сбор ошибок приложения, ротация логов "
      "Nginx и Django. Панель состояния и еженедельный отчёт по доступности.")

    H2("9.6. Локализация")
    P("Кодировка UTF-8, часовой пояс Europe/Moscow, российские форматы дат и телефонов. "
      "Английская версия — британский английский по согласованию с заказчиком.")

    H1("10. Хостинг и развёртывание")

    H2("10.1. Требования к серверу")
    P("VPS: 4 vCPU, 8 ГБ оперативной памяти, 60 ГБ NVMe, Ubuntu 24.04 LTS, размещение "
      "в Российской Федерации. Конфигурация рассчитана на Django, PostgreSQL "
      "и два процесса Nuxt SSR. Должна сохраняться возможность масштабирования "
      "до 8 vCPU и 16 ГБ без миграции данных.")

    H2("10.2. Состав продакшн-окружения")
    B("Nginx: TLS, статика Nuxt, проксирование /api и /admin на Gunicorn, остальных запросов — на Node SSR;")
    B("Gunicorn: три воркера Django (API и административная часть);")
    B("Node.js 22: SSR-сервер Nuxt, два экземпляра за Nginx;")
    B("PostgreSQL 17: локальная установка, отдельный том данных;")
    B("Redis: кэш и фоновые задачи (опционально);")
    B("Certbot: выпуск и автопродление сертификатов;")
    B("UFW, fail2ban, unattended-upgrades.")

    H2("10.3. Домен и TLS")
    P("Основной домен ds-proaudio.ru, домен www перенаправляется на основной. "
      "Сертификат Let's Encrypt с автопродлением. DNS-записи настраиваются "
      "у регистратора заказчика.")

    H2("10.4. Корпоративная почта")
    P("Отправка писем через внешний SMTP-сервис (Яндекс 360 или Mail.ru для бизнеса). "
      "Настраиваются SPF, DKIM и DMARC. Письма с форм не должны попадать в спам: "
      "проверка на mail-tester — не ниже 9 из 10.")

    H2("10.5. CI/CD и регламент выпуска")
    P("Код хранится в Git-репозитории. Конвейер бэкенда: линтер, тесты, сборка образа. "
      "Конвейер фронтенда: ESLint, проверка типов, Vitest, сборка Nuxt. Сквозные тесты "
      "Playwright прогоняются на stage. Развёртывание на stage выполняется автоматически, "
      "на prod — после подтверждения. Откат — переключением на предыдущие теги образов. "
      "Миграции применяются до запуска новой версии приложения.")

    H2("10.6. Документация")
    P("README с описанием запуска, инструкция редактора со скриншотами, инструкция "
      "администратора, регламент резервного копирования и восстановления.")

    H1("11. Этапы и сроки")
    table(
        ("№", "Этап", "Результат", "Длительность, р. д."),
        [
            ("1", "Аналитика и проектирование", "согласованная модель данных, карта URL, прототипы", "5"),
            ("2", "Каркас, модели, CMS", "работающий стенд, административная часть, миграции", "10"),
            ("3", "Импорт данных", "91 товар, 11 категорий, 24 серии, контентные страницы", "7"),
            ("4", "API каталога и контента", "REST API, OpenAPI-схема, генерация типов", "8"),
            ("5", "Фронтенд: каталог", "главная, каталог, серия, карточка товара на Vue", "12"),
            ("6", "Фронтенд: контентные разделы", "отрасли, технологии, компания, блог, аренда", "10"),
            ("7", "Формы, поиск, SEO, EN", "рабочие формы, поиск, sitemap, hreflang", "10"),
            ("8", "Тестирование и приёмка", "пройденный чек-лист, исправленные замечания", "6"),
            ("9", "Развёртывание и передача", "боевой сайт, документация, обучение", "4"),
            ("", "Итого", "", "72"),
        ],
        (1.0, 4.6, 8.6, 2.8),
        caption="План работ",
        center_cols=(0, 3),
    )
    P("72 рабочих дня соответствуют примерно 14–15 календарным неделям при полной "
      "занятости команды из backend- и frontend-разработчика. Срок уточняется "
      "по итогам этапа 1 и зависит от скорости предоставления контента заказчиком.")

    H1("12. Порядок приёмки")

    H2("12.1. Процедура")
    P("Приёмка проводится на stage по чек-листу из раздела 12.2. Заказчик имеет "
      "5 рабочих дней на замечания. Критические дефекты устраняются до подписания акта, "
      "остальные — по согласованному графику.")

    H2("12.2. Критерии приёмки")
    NUM(1, "Все 11 категорий, 24 серии и 91 карточка товара доступны, данные совпадают с макетом.")
    NUM(2, "161 позиция каталога присутствует, дубли объединены, связи категорий работают.")
    NUM(3, "Каждый из 383 существующих URL отвечает кодом 200 или 301 на актуальный адрес; 404 отсутствуют.")
    NUM(4, "Редактор без разработчика создаёт страницу, добавляет товар, меняет меню и публикует.")
    NUM(5, "Заявка сохраняется в базе, приходит на email и защищена от спама; согласие обязательно.")
    NUM(6, "Поиск находит товар по названию и артикулу, статью — по тексту, на обоих языках.")
    NUM(7, "Переключение RU/EN сохраняет страницу, hreflang сформирован корректно.")
    NUM(8, "Микроразметка Product и BreadcrumbList проходит валидацию Rich Results Test "
           "и присутствует в исходном HTML без выполнения JavaScript.")
    NUM(9, "Исходный HTML ключевых страниц содержит title, description, canonical и hreflang "
           "(проверка через view-source); sitemap.xml полон, robots.txt корректен.")
    NUM(10, "Lighthouse на мобильном: Performance не ниже 85, SEO не ниже 95, Accessibility не ниже 90.")
    NUM(11, "LCP ≤ 2,5 с и CLS ≤ 0,1 на главной и карточке товара при замере на 4G.")
    NUM(12, "HTTPS работает, http и www перенаправляются на основной адрес.")
    NUM(13, "Ежедневное резервное копирование настроено, восстановление проверено на stage.")
    NUM(14, "Тесты бэкенда и фронтенда проходят, сквозные сценарии Playwright зелёные.")
    NUM(15, "OpenAPI-схема актуальна, типы фронтенда сгенерированы из неё без расхождений.")
    NUM(16, "Документация передана: README, инструкции редактора и администратора.")
    NUM(17, "Проведено обучение: две сессии по 1,5 часа для редакторов и администратора.")

    H1("13. Гарантия и поддержка")
    P("Гарантия — 3 месяца с даты подписания акта. Дефекты, допущенные исполнителем, "
      "устраняются бесплатно. После гарантийного периода поддержка оказывается "
      "по отдельному договору.")
    table(
        ("Приоритет", "Описание", "Срок реакции"),
        [
            ("Критический", "сайт недоступен или не работают формы", "4 часа"),
            ("Высокий", "не работает ключевая функция", "1 рабочий день"),
            ("Средний", "ошибка в контенте или вёрстке", "3 рабочих дня"),
            ("Консультация", "вопросы по работе с CMS", "5 рабочих дней"),
        ],
        (4.0, 9.0, 4.0),
        caption="Уровни поддержки",
    )

    H1("14. Риски")
    table(
        ("Риск", "Вероятность", "Влияние", "Меры"),
        [
            ("Объём контента затягивает перенос 383 страниц", "высокая", "сроки",
             "приоритизация: сначала каталог и 30 ключевых страниц, остальное — по контент-плану"),
            ("Тяжёлые видео и 3D замедляют сайт", "средняя", "конверсия",
             "ленивая загрузка, постеры, fallback, лимит веса страницы"),
            ("Просадка SEO после смены URL", "средняя", "трафик",
             "карта 301-редиректов, сохранение метатегов, мониторинг позиций"),
            ("У заказчика нет Python-специалиста", "высокая", "поддержка",
             "простой стек, документация, гарантия, обучение"),
            ("Правки дизайна после начала вёрстки", "высокая", "сроки и бюджет",
             "фиксация макета на этапе 1, изменения — через change request"),
            ("Потеря SEO из-за клиентского рендеринга", "средняя", "трафик",
             "SSR на Nuxt, проверка исходного HTML, мониторинг индексации"),
            ("Две кодовые базы и Node на продакшене усложняют поддержку", "высокая", "поддержка",
             "единый Docker Compose, общий пайплайн, контракт OpenAPI, документация"),
            ("Несоответствие 152-ФЗ", "средняя", "штрафы",
             "хостинг в РФ, согласия, политика, сопровождение уведомления РКН"),
        ],
        (5.4, 2.4, 2.6, 6.6),
        caption="Риски проекта",
    )

    H1("Приложение А. Карта разделов и объём страниц")
    table(
        ("Раздел", "Страниц", "Примеры адресов"),
        [
            ("Главная", "1", "/"),
            ("Каталог и категории", "12", "/catalog/, /catalog/line-arrays/"),
            ("Серии", "10", "/catalog/series/taura/"),
            ("Карточки товаров", "91", "/catalog/point-sources/cx-112/"),
            ("Технологии", "10", "/technologies/coaxial-cx/"),
            ("Отрасли", "33", "/industries/corporate/, /industries/hospitality/"),
            ("Аренда", "4", "/rental/compact/"),
            ("Компания", "22", "/company/about/, /company/contacts/"),
            ("Блог", "2", "/blog/"),
            ("Служебные", "3", "/404/, /privacy/"),
            ("Английская версия", "187", "/en/..."),
        ],
        (4.6, 2.4, 10.0),
        caption="Карта разделов",
        center_cols=(1,),
    )
    P("Итого 383 страницы, из них 9 файлов макета — рабочие черновики дизайнера "
      "(варианты карточек, прототипы меню, Main.dc.html), которые в сайт не переносятся. "
      "Полный перечень страниц с заголовками и метаданными — в файле docs/inventory.md.")
    P("Схема URL в таблице приведена как рекомендуемая: окончательный вариант "
      "фиксируется на этапе 1 вместе с картой редиректов со старых адресов.")


# ---------------------------------------------------------------------------
# Сборка документа
# ---------------------------------------------------------------------------

def main():
    setup_styles()
    setup_toc_styles()
    section = setup_page()
    setup_footer(section)

    title_page()
    page_break()
    document_info()
    page_break()
    toc_page()
    page_break()

    part1()
    part2()
    part3()

    settings_element = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings_element.append(update_fields)

    doc.core_properties.title = "Техническое задание на разработку корпоративного сайта DS PROAUDIO"
    doc.core_properties.subject = "Техническое задание"
    doc.core_properties.author = "DS PROAUDIO"
    doc.core_properties.comments = "Версия 1.0 от 30.11.2026"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Сохранено: {OUT}")
    print(f"Абзацев: {len(doc.paragraphs)}, таблиц: {len(doc.tables)}")


if __name__ == "__main__":
    main()
