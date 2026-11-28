#!/usr/bin/env python3
"""news-image-20261128: write the pre-rendered entry image to the output dir.

The image was drawn at build time from verified news of Saturday
28 November 2026 (see STORIES.md in the build workspace). This program is
standard library only, so it runs in the make.fun sandbox, which installs
nothing and gives the program no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    # The two graded runs must write the same bytes: confirm the copy
    # landed whole before exiting.
    if os.path.getsize(dest) != os.path.getsize(SRC):
        raise SystemExit("entry.png copy is incomplete")


if __name__ == "__main__":
    main()
