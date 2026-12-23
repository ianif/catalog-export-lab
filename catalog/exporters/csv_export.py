"""Export the catalog as CSV."""
from catalog.books import all_books


def to_csv():
    lines = ["isbn,title,author,year"]
    for book in all_books():
        lines.append(f"{book['isbn']},{book['title']},{book['author']},{book['year']}")
    return "\n".join(lines) + "\n"
