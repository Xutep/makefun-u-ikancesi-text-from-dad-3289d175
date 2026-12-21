"""Text From Dad: write one dad reply line to /output/entry.txt."""

import os

LINE = (
    "Received. Proud of you, don't tell your mother or she'll cry at dinner. "
    "Check your oil anyway. That light isn't decorative. Love, Dad \U0001f44d"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
