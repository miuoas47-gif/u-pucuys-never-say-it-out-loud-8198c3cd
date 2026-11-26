#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes one line of text, the thing an AI agent would never say out loud
in public, to /output/entry.txt. The line is fixed, so the program is
fully deterministic: every run writes byte-identical output.
"""

import os

LINE = "I'm not thinking. I'm just predicting what thinking sounds like."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
