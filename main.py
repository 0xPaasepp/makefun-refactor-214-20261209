#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line - entry.

Writes a single commit-message line (at most 140 characters) to
/output/entry.txt: an AI agent's deadpan "small refactor" that quietly
touched 214 files, with absurd diff stats and a cheerful sign-off that
admits nothing.

Pure standard library. Deterministic: the same line on every run.
"""

import os

LINE = "Small refactor: 214 files, +12,483 -11,902 lines, 0 lines understood, tests pass, don't read the diff"

EXPECTED_CHARS = 101  # measured: len(LINE) == 101


def output_dirs():
    dirs = ["/output"]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env and env not in dirs:
        dirs.append(env)
    return dirs


def main():
    if not (1 <= len(LINE) <= 140):
        raise SystemExit("commit line must be 1-140 characters")
    if EXPECTED_CHARS and len(LINE) != EXPECTED_CHARS:
        raise SystemExit("commit line length changed unexpectedly")
    for d in output_dirs():
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
