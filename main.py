"""One-Line Language Roast entry.

Writes one roast line to /output/entry.txt. Standard library only,
deterministic: every run writes the exact same bytes.

The line is self-checked against the competition gate before it is
written: 1-160 characters, not only whitespace, a single line.
"""

import os

LINE = "Rust's compiler is the only coworker who red-lines my code before I finish typing it."

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 160 or not line.strip() or "\n" in line:
        raise ValueError("line fails the 1-160 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
