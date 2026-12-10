"""In-memory book catalog."""

BOOKS = [
    {"isbn": "978-0140449136", "title": "The Odyssey", "author": "Homer", "year": -700},
    {"isbn": "978-0141439518", "title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813},
    {"isbn": "978-0451524935", "title": "1984", "author": "George Orwell", "year": 1949},
]


def all_books():
    return list(BOOKS)
