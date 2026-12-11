"""Entry for make.fun: The Houseplant's Long Memory.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = "No rush at all — I'll just keep drooping quietly in my dry soil while you water your phone for the fifth time today, love, your fern."

def write_entry(out_dir, text):
    """Write the entry, then read it back and verify it round-tripped."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt did not round-trip byte-for-byte"
    return path


def validate_entry(text):
    """A one-line houseplant note must be a single line with no stray whitespace."""
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in text, "one-line entry must be a single line"
    assert text.endswith("."), "entry must end with a full stop"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, limit 200"
    validate_entry(TEXT)
    write_entry(out_dir, TEXT)

if __name__ == "__main__":
    main()
