"""Export the catalog as a Markdown list."""
from catalog.books import all_books


def to_markdown():
    lines = ["# Catalog\n\n"]
    for book in all_books():
        lines.append("- **" + book["title"] + "** by " + book["author"] + "\n")
    return "".join(lines)
