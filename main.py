#!/usr/bin/env python3
"""Entry program for news-image-20261128.

Writes the front-page image for Saturday 28 November 2026 to the output
directory as entry.png. The picture itself is drawn ahead of time and kept
beside this file; running the program copies those exact bytes, so every
run produces the same file. Python standard library only, no network.

The page leads with the Kunar school blast, then the Ukraine drone
exchange, Taiwan's elections, Spain's snap vote and Victoria's change of
government, with Gaza, Kenya and Myanmar briefs and the day's markets.
"""
import os
import shutil
import sys

PICTURE = "entry.png"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, PICTURE)
    if not os.path.isfile(source):
        sys.exit("entry image not found next to main.py: " + PICTURE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(target_dir, PICTURE))


if __name__ == "__main__":
    main()
