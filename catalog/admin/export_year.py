"""Operator script: print the books from one year, for the yearly report.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.export_year 1949
"""
import sys

from catalog.db import connect


def books_in(year):
    conn = connect("catalog.db")
    return conn.execute("SELECT title, author FROM books WHERE year = ?", (int(year),)).fetchall()


if __name__ == "__main__":
    for title, author in books_in(sys.argv[1]):
        print(f"{title} - {author}")
