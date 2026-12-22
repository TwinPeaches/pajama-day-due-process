import os

# Single-line excuse for the pajama day bounty.
ENTRY_TEXT = (
    "I meant to change at lunch, but my sweatpants filed a motion to extend "
    "the deadline and I had to respect due process."
)

OUT_DIR = os.environ.get("ENTRY_OUT_DIR", "/output")


def main() -> None:
    """Write the single-line bounty entry to entry.txt."""
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
