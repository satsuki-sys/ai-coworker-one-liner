"""Entry for the AI Coworker One-Liner Sprint on make.fun.

Writes a single funny line about working with an AI coworker to
/output/entry.txt (UTF-8, well under the 120-character gate).
"""

import os

LINE = "My AI coworker took PTO for an update, returned as v3, and denied we'd ever met."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
