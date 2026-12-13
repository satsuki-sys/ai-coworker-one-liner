"""AI Coworker One-Liner Sprint entry.

Writes a single funny line about working with an AI coworker to
/output/entry.txt as UTF-8, within the 1-120 character limit.
"""

from pathlib import Path

LINE = (
    "My AI coworker read 400 pages overnight, boiled them down to one line, "
    "and still asked what the meeting was about."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
