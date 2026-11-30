#!/usr/bin/env python3
"""Генерация Excel-трекера плана работ: задачи, даты, Гант, вехи."""

import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_plan import HOLIDAYS, MILESTONES, START, STAGES  # noqa: E402

OUT = Path(r"D:\My Projects\Ds proaudio django\docs\План_работ_DS-PROAUDIO_v1.0.xlsx")

NAVY = "1F3864"
BLUE = "2E5496"
LIGHT = "E8EDF5"
ZEBRA = "F2F4F8"
GREY = "595959"

thin = Side(style="thin", color="C9CFDA")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

HEADER_FONT = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=10)
BOLD_FONT = Font(name="Calibri", size=10, bold=True)


def style_header(sheet, row, columns):
    for column in range(1, columns + 1):
        cell = sheet.cell(row=row, column=column)
        cell.font = HEADER_FONT
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
    sheet.row_dimensions[row].height = 30


def style_range(sheet, first_row, last_row, first_col, last_col, zebra=True):
    for row in range(first_row, last_row + 1):
        for column in range(first_col, last_col + 1):
            cell = sheet.cell(row=row, column=column)
            cell.border = border
            if cell.font is None or cell.font.name != "Calibri":
                cell.font = BODY_FONT
            cell.alignment = Alignment(
                vertical="center",
                horizontal=cell.alignment.horizontal or "left",
                wrap_text=cell.alignment.wrap_text or False,
            )
            if zebra and (row - first_row) % 2 == 1:
                cell.fill = PatternFill("solid", fgColor=ZEBRA)


def build():
    wb = Workbook()

    # --- строки задач ---
    rows = []
    offset = 0
    number = 0
    for stage in STAGES:
        for title, role, days in stage["tasks"]:
            number += 1
            start_day = offset + 1
            end_day = offset + days
            rows.append(
                {
                    "n": number,
                    "stage": f"{stage['n']}. {stage['title']}",
                    "task": title,
                    "role": role,
                    "days": days,
                    "start_day": start_day,
                    "end_day": end_day,
                }
            )
            offset += days
    last_row = len(rows) + 1

    # --- Параметры ---
    ws = wb.active
    ws.title = "Параметры"
    ws["A1"] = "Параметр"
    ws["B1"] = "Значение"
    style_header(ws, 1, 2)

    ws["A2"] = "Старт проекта"
    ws["B2"] = START
    ws["B2"].number_format = "DD.MM.YYYY"
    ws["A3"] = "Резерв, рабочих дней"
    ws["B3"] = 7
    ws["A4"] = "Окончание плана"
    ws["B4"] = "=WORKDAY.INTL(B2,71,1,Праздники)"
    ws["B4"].number_format = "DD.MM.YYYY"
    ws["A5"] = "Окончание с резервом"
    ws["B5"] = "=WORKDAY.INTL(B2,71+B3,1,Праздники)"
    ws["B5"].number_format = "DD.MM.YYYY"
    ws["A6"] = "Всего задач"
    ws["B6"] = last_row - 1
    ws["A7"] = "Всего дней"
    ws["B7"] = "=SUM(План!E2:E{}".format(last_row) + ")"

    ws["A9"] = "Праздничные дни"
    ws["A9"].font = BOLD_FONT
    holiday_rows = sorted(HOLIDAYS)
    for index, holiday in enumerate(holiday_rows, start=10):
        cell = ws.cell(row=index, column=1, value=holiday)
        cell.number_format = "DD.MM.YYYY"

    ws["A8"] = "Дата"
    style_header(ws, 8, 1)
    for row in range(10, 10 + len(holiday_rows)):
        ws.cell(row=row, column=1).border = border

    first_holiday = 10
    last_holiday = 9 + len(holiday_rows)
    wb.defined_names["Праздники"] = DefinedName(
        "Праздники", attr_text=f"Параметры!$A${first_holiday}:$A${last_holiday}"
    )

    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 18
    for row in range(2, 8):
        ws.cell(row=row, column=1).font = BODY_FONT
        ws.cell(row=row, column=1).border = border
        ws.cell(row=row, column=2).border = border
        ws.cell(row=row, column=2).font = BOLD_FONT
        ws.cell(row=row, column=2).alignment = Alignment(horizontal="center")

    # --- План ---
    plan = wb.create_sheet("План")
    headers = [
        "№",
        "Этап",
        "Задача",
        "Роль",
        "Дней",
        "День начала",
        "День окончания",
        "Дата начала",
        "Дата окончания",
        "Статус",
        "Нед. с",
        "Нед. по",
    ]
    plan.append(headers)
    style_header(plan, 1, len(headers))

    for index, item in enumerate(rows, start=2):
        plan.cell(row=index, column=1, value=item["n"])
        plan.cell(row=index, column=2, value=item["stage"])
        plan.cell(row=index, column=3, value=item["task"])
        plan.cell(row=index, column=4, value=item["role"])
        plan.cell(row=index, column=5, value=item["days"])
        plan.cell(row=index, column=6, value=item["start_day"])
        plan.cell(row=index, column=7, value=item["end_day"])
        plan.cell(
            row=index,
            column=8,
            value=f"=WORKDAY.INTL(Параметры!$B$2,ROUNDUP(F{index}-1,0),1,Праздники)",
        )
        plan.cell(
            row=index,
            column=9,
            value=f"=WORKDAY.INTL(Параметры!$B$2,ROUNDUP(G{index}-1,0),1,Праздники)",
        )
        plan.cell(row=index, column=10, value="Не начата")
        plan.cell(row=index, column=11, value=f"=INT((F{index}-1)/5)+1")
        plan.cell(row=index, column=12, value=f"=INT((G{index}-1)/5)+1")
        plan.cell(row=index, column=8).number_format = "DD.MM.YYYY"
        plan.cell(row=index, column=9).number_format = "DD.MM.YYYY"

    style_range(plan, 2, last_row, 1, len(headers))
    for row in range(2, last_row + 1):
        plan.cell(row=row, column=1).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=5).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=6).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=7).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=10).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=11).alignment = Alignment(horizontal="center")
        plan.cell(row=row, column=12).alignment = Alignment(horizontal="center")

    widths = [5, 34, 52, 12, 7, 11, 13, 13, 13, 12, 8, 8]
    for column, width in enumerate(widths, start=1):
        plan.column_dimensions[get_column_letter(column)].width = width

    plan.freeze_panes = "A2"
    plan.auto_filter.ref = f"A1:L{last_row}"

    status_validation = DataValidation(
        type="list",
        formula1='"Не начата,В работе,Готово,Принята"',
        allow_blank=True,
    )
    plan.add_data_validation(status_validation)
    status_validation.add(f"J2:J{last_row}")

    # --- Гант ---
    gantt = wb.create_sheet("Гант")
    gantt.cell(row=1, column=1, value="Задача")
    for week in range(1, 16):
        gantt.cell(row=1, column=week + 1, value=week)
    style_header(gantt, 1, 16)

    for index, item in enumerate(rows, start=2):
        gantt.cell(row=index, column=1, value=item["task"])
        gantt.cell(row=index, column=1).font = BODY_FONT
        for week in range(2, 17):
            gantt.cell(row=index, column=week).border = border

    gantt.column_dimensions["A"].width = 56
    for week in range(2, 17):
        gantt.column_dimensions[get_column_letter(week)].width = 4.6

    gantt.conditional_formatting.add(
        f"B2:P{last_row}",
        FormulaRule(
            formula=[f"AND(B$1>=План!$K2,B$1<=План!$L2)"],
            fill=PatternFill("solid", fgColor=BLUE),
        ),
    )

    gantt.freeze_panes = "B2"
    gantt.sheet_view.zoomScale = 110

    # --- Вехи ---
    milestones = wb.create_sheet("Вехи")
    milestones.append(["Веха", "Событие", "День", "Дата"])
    style_header(milestones, 1, 4)

    for index, (code, title, stage_number) in enumerate(MILESTONES, start=2):
        stage = next(item for item in STAGES if item["n"] == stage_number)
        day = sum(s["days"] for s in STAGES if s["n"] < stage_number) + stage["days"]
        milestones.cell(row=index, column=1, value=code)
        milestones.cell(row=index, column=2, value=title)
        milestones.cell(row=index, column=3, value=day)
        milestones.cell(
            row=index,
            column=4,
            value=f"=WORKDAY.INTL(Параметры!$B$2,C{index}-1,1,Праздники)",
        )
        milestones.cell(row=index, column=4).number_format = "DD.MM.YYYY"

    style_range(milestones, 2, 1 + len(MILESTONES), 1, 4)
    for column, width in enumerate([10, 56, 8, 14], start=1):
        milestones.column_dimensions[get_column_letter(column)].width = width
    for row in range(2, 2 + len(MILESTONES)):
        milestones.cell(row=row, column=1).alignment = Alignment(horizontal="center")
        milestones.cell(row=row, column=3).alignment = Alignment(horizontal="center")

    # --- Сводка ---
    summary = wb.create_sheet("Сводка")
    summary.append(["Роль", "Задач", "Дней", "Доля дней"])
    style_header(summary, 1, 4)

    roles = []
    for item in rows:
        if item["role"] not in roles:
            roles.append(item["role"])

    for index, role in enumerate(roles, start=2):
        summary.cell(row=index, column=1, value=role)
        summary.cell(row=index, column=2, value=f'=COUNTIF(План!$D$2:$D${last_row},A{index})')
        summary.cell(row=index, column=3, value=f'=SUMIF(План!$D$2:$D${last_row},A{index},План!$E$2:$E${last_row})')
        summary.cell(
            row=index,
            column=4,
            value=f"=IF($C${len(roles) + 2}=0,0,C{index}/$C${len(roles) + 2})",
        )
        summary.cell(row=index, column=4).number_format = "0%"

    total_row = len(roles) + 2
    summary.cell(row=total_row, column=1, value="Итого")
    summary.cell(row=total_row, column=2, value=f"=SUM(B2:B{total_row - 1})")
    summary.cell(row=total_row, column=3, value=f"=SUM(C2:C{total_row - 1})")
    summary.cell(row=total_row, column=4, value=f"=IF(C{total_row}=0,0,1)")
    summary.cell(row=total_row, column=4).number_format = "0%"

    style_range(summary, 2, total_row, 1, 4, zebra=False)
    for column in range(1, 5):
        summary.cell(row=total_row, column=column).font = BOLD_FONT
    for column, width in enumerate([22, 10, 10, 12], start=1):
        summary.column_dimensions[get_column_letter(column)].width = width

    # --- печать ---
    for sheet in (plan, gantt, milestones, summary):
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth = 1
        sheet.sheet_properties.pageSetUpPr.fitToPage = True

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"Сохранено: {OUT}")
    print(f"Задач: {len(rows)}, ролей: {len(roles)}")


if __name__ == "__main__":
    build()
