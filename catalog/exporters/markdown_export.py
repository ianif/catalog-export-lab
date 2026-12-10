"""Export the catalog as a Markdown list."""
from catalog.books import all_books


def to_markdown():
    md = "# Catalog\n\n"
    for book in all_books():
        md = md + "- **" + book["title"] + "** by " + book["author"] + "\n"
    return md
