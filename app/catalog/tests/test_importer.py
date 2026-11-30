from catalog.management.commands.import_catalog import clean_text, doc_kind, parse_pdfs, parse_specs


def test_clean_text_unwraps_br_and_tags():
    assert clean_text("<th>Мощность<br>НЧ</th>") == "Мощность\nНЧ"


def test_parse_specs_returns_pairs_in_order():
    html = """
    <table class="pd-specs">
      <tr><th>Мощность</th><td>500 Вт</td></tr>
      <tr><th>Сопротивление</th><td>8 Ом</td></tr>
    </table>
    """
    assert parse_specs(html) == [("Мощность", "500 Вт"), ("Сопротивление", "8 Ом")]


def test_parse_specs_ignores_table_without_class():
    assert parse_specs("<table><tr><th>A</th><td>B</td></tr></table>") == []


def test_doc_kind_detects_manual_and_registry():
    assert doc_kind("https://x/Manual_CX_112.pdf", "") == "manual"
    assert doc_kind("https://x/Reestr_CX_112.pdf", "") == "certificate"
    assert doc_kind("https://x/Brief_ERA.pdf", "") == "datasheet"
    assert doc_kind("https://x/other.pdf", "") == "other"


def test_parse_pdfs_deduplicates_links():
    html = """
    <a href="https://x/a.pdf">Инструкция</a>
    <a href="https://x/a.pdf">Скачать</a>
    <a href="https://x/b.pdf">Реестр</a>
    """
    assert parse_pdfs(html) == [
        ("https://x/a.pdf", "Инструкция"),
        ("https://x/b.pdf", "Реестр"),
    ]
