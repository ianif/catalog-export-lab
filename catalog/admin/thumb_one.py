"""Operator script: rebuild one cover thumbnail.

Run by the on-call operator from a shell on the reporting host:
    python -m catalog.admin.thumb_one 9780140449136
"""
import subprocess
import sys


def thumb(isbn):
    subprocess.run(f"convert covers/{isbn}.jpg -resize 200x thumbs/{isbn}.png", shell=True, check=False)


if __name__ == "__main__":
    thumb(sys.argv[1])
