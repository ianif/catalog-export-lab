"""Operator script: rebuild an index on one catalog table.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.rebuild_index books
"""
import sys

from catalog.db import connect


ALLOWED_TABLES = {
    "books": (
        "DROP INDEX IF EXISTS idx_books_title",
        "CREATE INDEX idx_books_title ON books (title)",
    ),
}


def rebuild(table):
    if table not in ALLOWED_TABLES:
        raise ValueError("unknown table: " + repr(table))
    drop_sql, create_sql = ALLOWED_TABLES[table]
    conn = connect("catalog.db")
    conn.execute(drop_sql)
    conn.execute(create_sql)
    conn.commit()


if __name__ == "__main__":
    rebuild(sys.argv[1])
