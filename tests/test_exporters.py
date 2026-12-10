from catalog.exporters.csv_export import to_csv
from catalog.exporters.html_export import to_html
from catalog.exporters.json_export import to_json_lines
from catalog.exporters.markdown_export import to_markdown


def test_csv_has_header_and_rows():
    assert to_csv().count("\n") == 4


def test_html_is_a_table():
    assert to_html().startswith("<table>")


def test_markdown_lists_every_book():
    assert to_markdown().count("- **") == 3


def test_json_lines():
    assert len(to_json_lines().splitlines()) == 3
