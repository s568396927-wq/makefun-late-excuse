"""One-line entry: 'Two Hours Late, One Perfect Excuse'.

Writes the excuse to /output/entry.txt as the program/v1 harness expects.
The joke: blame the GPS, and make the delay sound like a legal dispute
that had to be settled before anyone could move.
"""
import os

TEXT = (
    "My GPS and I had a disagreement about which one of us was lost, "
    "and it took two hours to settle it in court."
)


def main() -> None:
    # Harness limits: 1-180 characters, at most 25 words, one line.
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    line = " ".join(TEXT.split())  # collapse any stray whitespace
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
