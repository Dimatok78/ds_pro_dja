#!/usr/bin/env python3
"""Генерация плана работ (.docx) по проекту DS PROAUDIO."""

from datetime import date, timedelta
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(r"D:\My Projects\Ds proaudio django\docs\План_работ_DS-PROAUDIO_v1.0.docx")

NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x54, 0x96)
GREY = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Times New Roman"

START = date(2026, 12, 7)
HOLIDAYS = {date(2027, 1, d) for d in range(1, 9)} | {date(2027, 2, 23), date(2027, 3, 8)}

doc = Document()
TABLE_NO = 0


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
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.2
    normal.paragraph_format.space_after = Pt(4)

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

    bullet = doc.styles["List Bullet"]
    set_style_font(bullet, size=11)
    bullet.paragraph_format.space_after = Pt(2)
    bullet.paragraph_format.line_spacing = 1.15

    for name, size, before, after, bold in (("TOC 1", 10.5, 6, 2, True), ("TOC 2", 10, 0, 1, False)):
        try:
            style = doc.styles[name]
        except KeyError:
            continue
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
    paragraph = section.footer.paragraphs[0]
    paragraph.text = ""
    paragraph.paragraph_format.tab_stops.add_tab_stop(Cm(17), WD_TAB_ALIGNMENT.RIGHT)
    run = paragraph.add_run("DS PROAUDIO · План работ · версия 1.0\t")
    run.font.name = FONT
    run.font.size = Pt(8)
    run.font.color.rgb = GREY
    add_field(paragraph, "PAGE")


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


def P(text, bold=False, italic=False, size=None, color=None, align=None,
      space_before=None, space_after=None):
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
    return paragraph


def B(text):
    paragraph = doc.add_paragraph(text, style="List Bullet")
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(2)
    for run in paragraph.runs:
        run.font.name = FONT
        run.font.size = Pt(11)
    return paragraph


def NUM(text, bold=False):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.left_indent = Cm(0.7)
    paragraph.paragraph_format.space_after = Pt(2)
    run = paragraph.add_run(text)
    run.font.name = FONT
    run.font.size = Pt(11)
    run.bold = bold
    return paragraph


def table(headers, rows, widths, caption=None, fs=9.5, center_cols=(), font_bold_first_col=False):
    global TABLE_NO
    if caption:
        TABLE_NO += 1
        cp = doc.add_paragraph()
        cr = cp.add_run(f"Таблица {TABLE_NO} — {caption}")
        cr.font.name = FONT
        cr.font.size = Pt(9)
        cr.italic = True
        cr.font.color.rgb = GREY
        cp.paragraph_format.space_before = Pt(8)
        cp.paragraph_format.space_after = Pt(3)
        cp.paragraph_format.keep_with_next = True

    table_obj = doc.add_table(rows=1, cols=len(headers))
    table_obj.style = "Table Grid"
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_obj.autofit = False

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    table_obj._tbl.tblPr.append(layout)

    for index, width in enumerate(widths):
        table_obj.columns[index].width = Cm(width)

    header_row = table_obj.rows[0]
    header_row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))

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
            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER if col_index in center_cols else WD_ALIGN_PARAGRAPH.LEFT
            )
            run = paragraph.add_run(str(value))
            run.font.name = FONT
            run.font.size = Pt(fs)
            run.bold = font_bold_first_col and col_index == 0

    for data_row in table_obj.rows:
        data_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

    for cell in header_row.cells:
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


# --- Календарь --------------------------------------------------------------

def workday(start: date, offset: int) -> date:
    current = start
    added = 0
    while added < offset:
        current += timedelta(days=1)
        if current.weekday() < 5 and current not in HOLIDAYS:
            added += 1
    return current


def fmt(value: date) -> str:
    return value.strftime("%d.%m.%Y")


# --- Данные плана -----------------------------------------------------------

STAGES = [
    {
        "n": 1,
        "title": "Аналитика и проектирование",
        "days": 5,
        "result": "согласованная модель данных, карта URL, черновик OpenAPI",
        "tasks": [
            ("Интервью с заказчиком, уточнение требований", "Аналитик", 1),
            ("Модель данных и схема базы", "Backend", 1.5),
            ("Карта URL и карта 301-редиректов", "Backend", 1),
            ("Черновик API-контракта (OpenAPI)", "Backend", 1),
            ("Прототипы ключевых экранов", "Frontend", 0.5),
        ],
    },
    {
        "n": 2,
        "title": "Каркас, модели, CMS",
        "days": 10,
        "result": "работающий стенд, модели каталога, админка Wagtail",
        "tasks": [
            ("Модели каталога и миграции", "Backend", 2.5),
            ("Wagtail: страницы, сниппеты, редактор", "Backend", 2.5),
            ("Роли, права, медиатека", "Backend", 1),
            ("SEO-поля, редиректы, настройки сайта", "Backend", 1),
            ("Тесты моделей", "Backend", 1),
            ("Демонстрация заказчику", "Аналитик", 0.5),
            ("Доработки по итогам демонстрации", "Backend", 1.5),
        ],
    },
    {
        "n": 3,
        "title": "Импорт данных",
        "days": 7,
        "result": "91 товар, 11 категорий, 24 серии, текстовые страницы",
        "tasks": [
            ("Парсер products.json и JSON-LD", "Backend", 2),
            ("Дедупликация и связи категорий", "Backend", 1),
            ("Импорт изображений и конвертация в WebP", "Backend", 1.5),
            ("Импорт текстовых страниц", "Backend", 1.5),
            ("Отчёт импорта и сверка с макетом", "Аналитик", 1),
        ],
    },
    {
        "n": 4,
        "title": "API каталога и контента",
        "days": 8,
        "result": "REST API, OpenAPI-схема, кэширование",
        "tasks": [
            ("Эндпоинты каталога и карточки товара", "Backend", 2),
            ("Эндпоинты страниц, кейсов, технологий, статей", "Backend", 1.5),
            ("Поиск и фильтры", "Backend", 1.5),
            ("Кэширование, ETag, ограничение частоты", "Backend", 1),
            ("Тесты API и актуализация схемы", "Backend", 2),
        ],
    },
    {
        "n": 5,
        "title": "Фронтенд: каталог",
        "days": 12,
        "result": "главная, каталог, серия, карточка товара",
        "tasks": [
            ("Дизайн-система и базовые компоненты", "Frontend", 2),
            ("Главная страница", "Frontend", 2),
            ("Каталог и категории", "Frontend", 2),
            ("Серия и карточка товара", "Frontend", 3),
            ("Медиа: видео, 3D-шоурум, галереи", "Frontend", 2),
            ("Адаптив и проверка на устройствах", "Frontend", 1),
        ],
    },
    {
        "n": 6,
        "title": "Фронтенд: контентные разделы",
        "days": 10,
        "result": "отрасли, технологии, компания, аренда, блог",
        "tasks": [
            ("Отрасли и кейсы", "Frontend", 2),
            ("Технологии и статьи", "Frontend", 2),
            ("Раздел «Компания» (22 страницы)", "Frontend", 2.5),
            ("Аренда", "Frontend", 1),
            ("Блог", "Frontend", 1),
            ("Адаптив и проверка", "Frontend", 1.5),
        ],
    },
    {
        "n": 7,
        "title": "Формы, поиск, SEO, EN",
        "days": 10,
        "result": "рабочие формы, поиск, sitemap, hreflang",
        "tasks": [
            ("Формы и антиспам", "Backend", 2),
            ("Поиск на фронтенде", "Frontend", 1.5),
            ("SEO: мета, sitemap, robots, JSON-LD", "Backend", 2),
            ("Мультиязычность RU/EN", "Frontend", 2),
            ("Карта 301-редиректов", "Backend", 1.5),
            ("Аудит Lighthouse и исправления", "Frontend", 1),
        ],
    },
    {
        "n": 8,
        "title": "Тестирование и приёмка",
        "days": 6,
        "result": "пройденный чек-лист, исправленные замечания",
        "tasks": [
            ("Сквозные сценарии Playwright", "QA", 2),
            ("Кросс-браузерное и мобильное тестирование", "QA", 1),
            ("Приёмочный чек-лист", "Аналитик", 1),
            ("Исправление замечаний", "Команда", 2),
        ],
    },
    {
        "n": 9,
        "title": "Развёртывание и передача",
        "days": 4,
        "result": "боевой сайт, документация, обучение",
        "tasks": [
            ("Прод-конфигурация: Nginx, Gunicorn, Node", "DevOps", 1.5),
            ("HTTPS, бэкапы, мониторинг", "DevOps", 1),
            ("Перенос данных и запуск", "Backend", 0.5),
            ("Обучение и передача документации", "Аналитик", 1),
        ],
    },
]

MILESTONES = [
    ("М1", "Модель данных и API-контракт согласованы", 1),
    ("М2", "CMS и модели каталога готовы, демо проведено", 2),
    ("М3", "Каталог импортирован и сверен с макетом", 3),
    ("М4", "API каталога и контента готово", 4),
    ("М5", "Каталог и карточки товара на фронтенде", 5),
    ("М6", "Все контентные разделы готовы", 6),
    ("М7", "Формы, поиск, SEO и английская версия готовы", 7),
    ("М8", "Приёмка пройдена", 8),
    ("М9", "Сайт запущен, документация передана", 9),
]


def schedule():
    offset = 0
    for stage in STAGES:
        stage["offset"] = offset
        stage["end_offset"] = offset + stage["days"] - 1
        stage["start_date"] = workday(START, offset)
        stage["end_date"] = workday(START, offset + stage["days"] - 1)
        stage["week_from"] = offset // 5 + 1
        stage["week_to"] = (offset + stage["days"] - 1) // 5 + 1
        offset += stage["days"]
    return offset


TOTAL_DAYS = sum(stage["days"] for stage in STAGES)
TOTAL_END = workday(START, TOTAL_DAYS - 1)


# --- Сборка документа -------------------------------------------------------

def title_page():
    P("DS PROAUDIO", size=12, color=GREY, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=90)
    hrule()

    P("ПЛАН РАБОТ", size=30, bold=True, color=NAVY,
      align=WD_ALIGN_PARAGRAPH.CENTER, space_before=90, space_after=6)
    P("по проекту «Корпоративный сайт DS PROAUDIO»", size=15,
      color=RGBColor(0x33, 0x33, 0x33), align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)
    P("ds-proaudio.ru", size=13, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=120)

    P("Версия 1.0", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    P("30 ноября 2026 г.", size=11, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    P(f"Старт {fmt(START)} · {TOTAL_DAYS} рабочих дня · окончание {fmt(TOTAL_END)}",
      size=10, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=100)

    P("Документ детализирует этапы технического задания ТЗ-DSPA-2026-01 "
      "до задач, сроков и вех.",
      size=9, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True)


def document_info():
    P("Сведения о документе", bold=True, size=13, color=NAVY, space_after=8)
    table(
        ("Параметр", "Значение"),
        [
            ("Наименование", "План работ по проекту «Корпоративный сайт DS PROAUDIO»"),
            ("Основание", "Техническое задание ТЗ-DSPA-2026-01"),
            ("Версия", "1.0"),
            ("Дата", "30.11.2026"),
            ("Плановая дата старта", fmt(START)),
            ("Длительность", f"{TOTAL_DAYS} рабочих дней (около 15 недель)"),
            ("Плановое окончание", fmt(TOTAL_END)),
            ("Резерв", "7 рабочих дней сверх плана (не входит в 72 дня)"),
        ],
        (4.6, 12.4),
        caption="Общие сведения о плане",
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


def gantt_chart():
    weeks = 15
    headers = ["Этап / неделя"] + [str(i) for i in range(1, weeks + 1)]
    widths = [6.8] + [0.68] * weeks

    table_obj = doc.add_table(rows=1, cols=len(headers))
    table_obj.style = "Table Grid"
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_obj.autofit = False

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    table_obj._tbl.tblPr.append(layout)

    for index, width in enumerate(widths):
        table_obj.columns[index].width = Cm(width)

    header_row = table_obj.rows[0]
    header_row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for index, title in enumerate(headers):
        cell = header_row.cells[index]
        cell.width = Cm(widths[index])
        shade(cell, "1F3864")
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run(title)
        run.font.name = FONT
        run.font.size = Pt(8)
        run.bold = True
        run.font.color.rgb = WHITE

    for stage in STAGES:
        cells = table_obj.add_row().cells
        cells[0].width = Cm(widths[0])
        paragraph = cells[0].paragraphs[0]
        paragraph.paragraph_format.space_after = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run(f"{stage['n']}. {stage['title']}")
        run.font.name = FONT
        run.font.size = Pt(8)

        for week in range(1, weeks + 1):
            cell = cells[week]
            cell.width = Cm(widths[week])
            if stage["week_from"] <= week <= stage["week_to"]:
                shade(cell, "2E5496")
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.paragraph_format.line_spacing = 1.0
            paragraph.add_run("").font.size = Pt(6)

    for data_row in table_obj.rows:
        data_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(0)
    spacer.add_run("").font.size = Pt(2)


def wbs_table():
    global TABLE_NO
    TABLE_NO += 1
    cp = doc.add_paragraph()
    cr = cp.add_run(f"Таблица {TABLE_NO} — Состав работ по этапам")
    cr.font.name = FONT
    cr.font.size = Pt(9)
    cr.italic = True
    cr.font.color.rgb = GREY
    cp.paragraph_format.space_before = Pt(8)
    cp.paragraph_format.space_after = Pt(3)
    cp.paragraph_format.keep_with_next = True

    widths = [11.8, 3.8, 1.4]
    headers = ["Задача", "Роль", "Дней"]
    table_obj = doc.add_table(rows=1, cols=3)
    table_obj.style = "Table Grid"
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_obj.autofit = False

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    table_obj._tbl.tblPr.append(layout)

    for index, width in enumerate(widths):
        table_obj.columns[index].width = Cm(width)

    header_row = table_obj.rows[0]
    header_row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for index, title in enumerate(headers):
        cell = header_row.cells[index]
        cell.width = Cm(widths[index])
        shade(cell, "1F3864")
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if index > 0 else WD_ALIGN_PARAGRAPH.LEFT
        paragraph.paragraph_format.space_after = Pt(1)
        run = paragraph.add_run(title)
        run.font.name = FONT
        run.font.size = Pt(9)
        run.bold = True
        run.font.color.rgb = WHITE

    for stage in STAGES:
        header_cells = table_obj.add_row().cells
        merged = header_cells[0].merge(header_cells[1]).merge(header_cells[2])
        shade(merged, "E8EDF5")
        paragraph = merged.paragraphs[0]
        paragraph.paragraph_format.space_after = Pt(1)
        paragraph.paragraph_format.space_before = Pt(2)
        paragraph.paragraph_format.keep_with_next = True
        run = paragraph.add_run(
            f"Этап {stage['n']}. {stage['title']} — {stage['days']} дн., "
            f"{fmt(stage['start_date'])}–{fmt(stage['end_date'])}"
        )
        run.font.name = FONT
        run.font.size = Pt(9)
        run.bold = True
        run.font.color.rgb = NAVY

        for title, role, days in stage["tasks"]:
            cells = table_obj.add_row().cells
            values = (title, role, f"{days:g}")
            for index, value in enumerate(values):
                cell = cells[index]
                cell.width = Cm(widths[index])
                paragraph = cell.paragraphs[0]
                paragraph.paragraph_format.space_after = Pt(1)
                paragraph.paragraph_format.line_spacing = 1.0
                if index > 0:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = paragraph.add_run(value)
                run.font.name = FONT
                run.font.size = Pt(9)

    for data_row in table_obj.rows:
        data_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(0)
    spacer.add_run("").font.size = Pt(2)


def part1():
    H1("1. Назначение плана")
    P("План детализирует этапы раздела 11 технического задания до задач, оценивает "
      "длительность и последовательность работ, фиксирует вехи и порядок контроля. "
      "Границы плана совпадают с границами проекта по ТЗ: работы вне их объёма "
      "оформляются отдельным соглашением.")
    P(f"Плановая длительность — {TOTAL_DAYS} рабочих дней. При старте {fmt(START)} "
      f"работы завершаются {fmt(TOTAL_END)}. Даты пересчитываются при сдвиге старта: "
      "праздничные дни Российской Федерации учтены.")

    H1("2. Текущий статус")
    P("На момент выпуска плана выполнены подготовительные работы, не входящие "
      "в основные этапы:")
    B("техническое задание выпущено в версии 1.0;")
    B("развёрнут рабочий стек: Django 5.2 + DRF, Wagtail 6.4, PostgreSQL 17, Redis, "
      "Nuxt 3 с серверным рендерингом;")
    B("работают health-check, OpenAPI-схема, тесты бэкенда и фронтенда, линтеры.")
    P("Это закрывает часть этапа 2 «Каркас, модели, CMS». Освободившиеся 2 дня "
      "переносятся в резерв и не уменьшают общую длительность.")

    H1("3. Принципы планирования")
    B("рабочая неделя — 5 дней по 8 часов, праздники РФ исключены;")
    B("оценки — в рабочих днях с округлением до 0,5;")
    B("этапы идут последовательно, внутри этапа backend и frontend работают параллельно;")
    B("каждый этап завершается демонстрацией результата заказчику;")
    B("сверх плана заложен резерв 7 рабочих дней (около 10%), расходуется по согласованию сторон.")

    H1("4. Команда и роли")
    table(
        ("Роль", "Загрузка", "Зона ответственности"),
        [
            ("Аналитик / руководитель проекта", "0,3", "требования, приёмка, отчётность, коммуникация"),
            ("Backend-разработчик", "1,0", "модели, API, CMS, импорт, SEO-технические требования"),
            ("Frontend-разработчик", "1,0", "Nuxt, вёрстка, компоненты, SSR, производительность"),
            ("DevOps", "0,2", "окружения, продакшн, бэкапы, мониторинг"),
            ("QA", "0,3", "сквозные тесты, кросс-браузерность, приёмочный чек-лист"),
            ("Дизайнер", "0,2", "консультации по макету, состояния компонентов"),
        ],
        (5.4, 2.2, 9.4),
        caption="Команда проекта",
        center_cols=(1,),
    )

    H1("5. Состав работ")
    P("Ниже — задачи по этапам с оценкой в рабочих днях и номером дня от старта. "
      "Сумма оценок совпадает с длительностью этапов в ТЗ.")
    wbs_table()

    H1("6. Календарный план")
    rows = []
    for stage in STAGES:
        rows.append((
            f"{stage['n']}. {stage['title']}",
            stage["days"],
            f"Д{stage['offset'] + 1}–Д{stage['end_offset'] + 1}",
            f"{fmt(stage['start_date'])}–{fmt(stage['end_date'])}",
            stage["result"],
        ))
    table(
        ("Этап", "Дней", "Дни проекта", "Календарь", "Результат"),
        rows,
        (4.6, 1.2, 2.4, 3.4, 5.4),
        caption="Календарный план этапов",
        center_cols=(1, 2),
    )
    P("Диаграмма ниже показывает те же этапы по неделям. Недели условные — по пять "
      "рабочих дней; праздничные дни сдвигают календарные даты, но не длительность.")
    gantt_chart()

    H1("7. Вехи")
    rows = []
    for code, title, stage_number in MILESTONES:
        stage = next(item for item in STAGES if item["n"] == stage_number)
        rows.append((code, title, f"Д{stage['end_offset'] + 1}", fmt(stage["end_date"])))
    table(
        ("Веха", "Событие", "День", "Дата"),
        rows,
        (1.4, 10.4, 2.0, 3.2),
        caption="Контрольные точки проекта",
        center_cols=(0, 2, 3),
    )

    H1("8. Зависимости и критический путь")
    P("Этапы образуют последовательную цепочку: модель данных → CMS → импорт → API → "
      "фронтенд → контентные разделы → SEO и мультиязычность → тестирование → запуск. "
      "Это критический путь: задержка любого этапа сдвигает дату запуска.")
    B("этап 3 зависит от моделей этапа 2;")
    B("этап 4 зависит от импортированных данных этапа 3;")
    B("этап 5 зависит от API этапа 4;")
    B("этап 6 использует дизайн-систему этапа 5;")
    B("этап 7 требует готовых страниц этапов 5–6;")
    B("этапы 8 и 9 выполняются только после завершения предыдущих.")
    P("Параллельно с разработкой заказчик готовит контент и переводы. Это не входит "
      "в критический путь, но задерживает этапы 3 и 6, поэтому контент запрашивается "
      "с первого дня проекта.")

    H1("9. Риски и резерв")
    table(
        ("Риск", "Влияние", "Меры"),
        [
            ("Задержка контента и переводов от заказчика", "сдвиг этапов 3 и 6",
             "контент-план с первого дня, приоритизация 30 ключевых страниц"),
            ("Правки дизайна после начала вёрстки", "переделка компонентов",
             "фиксация макета на этапе 1, изменения через change request"),
            ("Изменение состава API после старта фронтенда", "переделка страниц",
             "контракт OpenAPI согласуется до этапа 5, версионирование /api/v1"),
            ("Тяжёлые видео и 3D замедляют фронтенд", "срыв метрик LCP",
             "ленивая загрузка, постеры, бюджет веса страницы"),
            ("Болезни и отпуска в команде", "сдвиг сроков",
             "резерв 7 дней, взаимозаменяемость внутри роли"),
        ],
        (6.2, 4.4, 6.4),
        caption="Риски календарного плана",
    )
    P("Резерв 7 рабочих дней не распределён по этапам и расходуется только по "
      "согласованию сторон. При отсутствии расходования он сокращает дату запуска.")

    H1("10. Отчётность и приёмка")
    B("еженедельный статус по пятницам: сделано, в работе, риски, отклонения от плана;")
    B("демонстрация результата этапа заказчику в последний день этапа;")
    B("приёмка этапов 8–9 по чек-листу раздела 12.2 ТЗ;")
    B("изменения объёма оформляются дополнительным соглашением с пересмотром сроков.")


def appendix():
    H1("Приложение А. Чек-лист готовности этапа")
    P("Этап считается завершённым, когда выполнены все пункты:")
    B("результат этапа передан заказчику и продемонстрирован;")
    B("код в репозитории, линтеры и тесты проходят;")
    B("миграции применяются на чистой базе;")
    B("документация обновлена;")
    B("замечания заказчика зафиксированы, критические устранены;")
    B("риски этапа переоценены, план следующего этапа подтверждён;")
    B("статус в трекере обновлён, отчёт отправлен.")


def main():
    setup_styles()
    section = setup_page()
    setup_footer(section)

    schedule()

    title_page()
    page_break()
    document_info()
    page_break()
    toc_page()
    page_break()

    part1()
    appendix()

    settings_element = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings_element.append(update_fields)

    doc.core_properties.title = "План работ по проекту «Корпоративный сайт DS PROAUDIO»"
    doc.core_properties.subject = "План работ"
    doc.core_properties.author = "DS PROAUDIO"
    doc.core_properties.comments = "Версия 1.0 от 30.11.2026"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Сохранено: {OUT}")
    print(f"Этапов: {len(STAGES)}, дней: {TOTAL_DAYS}, окончание: {fmt(TOTAL_END)}")


if __name__ == "__main__":
    main()
