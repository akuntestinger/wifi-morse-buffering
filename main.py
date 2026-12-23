#!/usr/bin/env python3
"""Write the locked bounty entry to ``entry.txt``.

Format: exactly one word for the Wi-Fi speed — "Morse" — followed by
an em dash and a five-word note ("even the dots are buffering."),
for 36 characters total, plus a trailing newline when written. The entry
text is locked; do not reword it.
"""
import os

ENTRY = "Morse — even the dots are buffering."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # chmod only the output file, never the output directory: the
    # grader reads entry.txt as a different user, so the file needs
    # to be world-readable, while chmod-ing a directory we may not
    # own can fail with EPERM and abort an otherwise good run.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
