"""Export the catalog as an HTML table."""
from catalog.books import all_books


def to_html():
    html = "<table>\n"
    for book in all_books():
        html += "<tr><td>" + book["title"] + "</td><td>" + book["author"] + "</td></tr>\n"
    html += "</table>\n"
    return html
