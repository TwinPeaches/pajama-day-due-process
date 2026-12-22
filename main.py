"""Write the pajama-day-due-process bounty entry to entry.txt."""

import os

# Single-line excuse for the pajama day bounty.
ENTRY_TEXT = (
    "I meant to change at lunch, but my sweatpants filed a motion to extend "
    "the deadline and I had to respect due process."
)

DEFAULT_OUT_DIR = "/output"
OUT_DIR = os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR)


def validate_entry(text: str) -> None:
    """Ensure the entry is a single line between 1 and 200 characters."""
    if not (1 <= len(text) <= 200) or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line of 1 to 200 characters.")


def main() -> None:
    """Write the single-line bounty entry to entry.txt."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
