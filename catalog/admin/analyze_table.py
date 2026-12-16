"""Operator script: refresh SQLite statistics for one catalog table.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.analyze_table books
"""
import sys

from catalog.db import connect


def analyze(table):
    conn = connect("catalog.db")
    conn.execute(f"ANALYZE {table}")
    conn.commit()


if __name__ == "__main__":
    analyze(sys.argv[1])
