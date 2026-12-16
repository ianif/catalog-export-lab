"""Operator script: clear old rows from one catalog table.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.vacuum_table books 1900
"""
import sys

from catalog.db import connect


ALLOWED_TABLES = {"books": "DELETE FROM books WHERE year < ?"}


def vacuum(table, before_year):
    if table not in ALLOWED_TABLES:
        raise ValueError("unknown table: " + repr(table))
    conn = connect("catalog.db")
    conn.execute(ALLOWED_TABLES[table], (int(before_year),))
    conn.commit()


if __name__ == "__main__":
    vacuum(sys.argv[1], sys.argv[2])
