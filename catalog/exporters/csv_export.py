"""Export the catalog as CSV."""
from catalog.books import all_books


def to_csv():
    out = "isbn,title,author,year\n"
    for book in all_books():
        out += f"{book['isbn']},{book['title']},{book['author']},{book['year']}\n"
    return out
