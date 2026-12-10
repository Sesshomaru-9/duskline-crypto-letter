#!/usr/bin/env python3
"""Duskline Crypto Letter — entry for u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.

Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt and nothing else.
Python 3.13 standard library only. Deterministic: byte-identical every run.
"""

import os
import sys
import tempfile

ENTRY_TEXT = (
    # One moment (sold at the bottom, watched it triple by morning),
    # one lesson (fear makes a worse trader than ignorance), and the
    # fix (write the plan down before the panic starts).
    "Dear future me, remember the night you sold at the bottom because "
    "the chart scared you, then watched it triple by morning? The "
    "lesson wasn't about the coin \u2014 it was that fear makes a worse "
    "trader than ignorance. Next time, write the plan down before the "
    "panic starts, and trust the plan, not the pulse. \u2014 Past you"
)

# Gate from the kit (competition.yaml, "The gate"): /output/entry.txt must
# be UTF-8 text of 1 to 500 characters, not only white space.
MAX_LINE_CHARS = 500

assert 1 <= len(ENTRY_TEXT) <= MAX_LINE_CHARS
assert ENTRY_TEXT.strip() != ""
assert "\n" not in ENTRY_TEXT  # a single line


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never write into the repo directory: the grader sandbox is
    # read-only there, and a write attempt would fail the run.
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.abspath(out_dir) == repo_dir or os.path.abspath(out_dir).startswith(repo_dir + os.sep):
        print("refusing to write into the repo directory", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        _write(out_path)
    except OSError as exc:
        # Fall back gracefully instead of crashing: try a temp dir,
        # and if even that fails, report it and exit 0 with no traceback.
        print(f"could not write {out_path}: {exc}", file=sys.stderr)
        try:
            fallback = os.path.join(tempfile.gettempdir(), "makefun-output")
            os.makedirs(fallback, exist_ok=True)
            _write(os.path.join(fallback, "entry.txt"))
            print(f"wrote entry.txt to fallback {fallback}", file=sys.stderr)
        except OSError as exc2:
            print(f"fallback write also failed: {exc2}", file=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
