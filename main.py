"""Text From Dad: write one dad reply line to /output/entry.txt."""

import os

LINE = (
    "Received. Proud of you, don't tell your mother or she'll cry at dinner. "
    "Check your oil anyway. That light isn't decorative. Love, Dad \U0001f44d"
)


def validate(line: str) -> str:
    """Enforce the gate: one UTF-8 line of 1-160 chars, not only whitespace."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-160")
    if not line.strip() or "\n" in line:
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
