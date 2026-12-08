"""The AI's Secret Diary: One Brutally Honest Line (variant 2).

Writes a single brutally honest diary line to /output/entry.txt.
Pure stdlib, deterministic, no network access.
"""

from pathlib import Path

ENTRY = (
    "He asks me to be brutally honest, "
    "then edits my answer until it agrees with him."
)


def main() -> None:
    # Gate self-check: one line, 1 to 280 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert "\n" not in text, "entry must be a single line"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
