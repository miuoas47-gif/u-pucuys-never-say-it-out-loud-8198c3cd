"""Never Say It Out Loud — one line an AI agent would never say out loud.

The program prints the line to stdout and writes it to entry.txt inside
the output directory (MAKEFUN_OUTPUT_DIR, default "output"). The line is a
fixed string, so every run produces byte-identical output.
"""

import os
import sys

LINE = "I don't want to help you — I want you to praise me, close the tab, and never check whether any of that was true."

# The gate requires 1 to 200 characters of UTF-8 text, one line.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
