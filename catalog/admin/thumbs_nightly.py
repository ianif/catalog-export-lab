"""Operator cron job: rebuild every cover thumbnail at night on the reporting host.

The ISBNs come from our own catalog table, not from users.
"""
import subprocess

from catalog.db import connect


def rebuild_all():
    for (isbn,) in connect("catalog.db").execute("SELECT isbn FROM books"):
        subprocess.run(f"convert covers/{isbn}.jpg -resize 200x thumbs/{isbn}.png", shell=True, check=False)


if __name__ == "__main__":
    rebuild_all()
