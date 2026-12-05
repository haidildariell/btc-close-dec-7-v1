"""Bitcoin Closing Price on 7 December — single price call entry.

Writes one fixed 150-character prediction sentence to /output/entry.txt.
Deterministic: every run produces byte-identical output.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry_text():
    """Assemble the single prediction sentence and validate its length."""
    text = (
        "Bitcoin closes 7 December at $45,231, the midpoint of the 41825 "
        "Dec 4 low and the 48636 Fib extension, where mean-reversion flow "
        "pins the daily close."
    )
    assert 1 <= len(text) <= 240, "entry text must be 1-240 characters"
    return text


def write_entry(path, text):
    """Write the entry text as UTF-8, creating the output directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, build_entry_text())


if __name__ == "__main__":
    main()
