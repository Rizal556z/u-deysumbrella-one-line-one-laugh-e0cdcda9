"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.
Pure Python standard library only.
"""

import os

ENTRY = "My umbrella filed for divorce: it said I only ever open up when it rains."

MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the competition's entry rules: one line, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
