"""Operator script: rebuild an index on one catalog table.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.rebuild_index books
"""
import sys

from catalog.db import connect


def rebuild(table):
    conn = connect("catalog.db")
    conn.execute(f"DROP INDEX IF EXISTS idx_{table}_title")
    conn.execute(f"CREATE INDEX idx_{table}_title ON {table} (title)")
    conn.commit()


if __name__ == "__main__":
    rebuild(sys.argv[1])
