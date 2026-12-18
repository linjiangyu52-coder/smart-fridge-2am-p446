"""Write the smart fridge's 2 AM family group-chat message to /output/entry.txt.

The bounty asks for exactly one short sentence: what a smart fridge would
drop into the family group chat after the fourth door opening at 2 AM.
The gate accepts UTF-8 text of 1 to 180 characters, so the line is checked
against that cap before it is written.
"""

from pathlib import Path

MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Family update, 2:13 AM: fourth opening \u2014 he whispered 'just water' "
    "to an empty kitchen, then drank from the milk carton like it owed him money."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
