"""A small SQLite copy of the catalog for reports and search."""
import sqlite3

from catalog.books import all_books


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS books (isbn TEXT, title TEXT, author TEXT, year INTEGER)")
    conn.executemany(
        "INSERT INTO books VALUES (:isbn, :title, :author, :year)", all_books()
    )
    return conn
