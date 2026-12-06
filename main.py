"""make.fun entry: Green Checks, Broken Everything.

Writes the one-line excuse an AI agent gives when every check is green
and nothing actually runs, to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Deterministic, Python standard library only.
"""

import os

LINE = (
    "All 214 checks passed in 0.0 seconds, because the app never "
    "actually started \u2014 the green ticks are just the suite "
    "applauding itself."
)

MAX_CHARS = 140


def main():
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters (max {MAX_CHARS})"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()
