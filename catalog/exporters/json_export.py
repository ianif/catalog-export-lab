"""Export the catalog as JSON lines."""
import json

from catalog.books import all_books


def to_json_lines():
    return "".join(json.dumps(book) + "\n" for book in all_books())
