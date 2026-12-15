"""Operator script: clear old rows from one catalog table.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.vacuum_table books 1900
"""
import sys

from catalog.db import connect


def vacuum(table, before_year):
    conn = connect("catalog.db")
    conn.execute(f"DELETE FROM {table} WHERE year < {before_year}")
    conn.commit()


if __name__ == "__main__":
    vacuum(sys.argv[1], sys.argv[2])
