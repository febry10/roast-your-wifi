"""Roast Your Wi-Fi: writes one brutal line to /output/entry.txt.

Entry for make.fun bounty "One Line, No Mercy: Roast Your Wi-Fi".
The gate requires /output/entry.txt to be UTF-8 text of 1 to 180
characters, not only white space.
"""

import os

ENTRY = (
    "My Wi-Fi drops the second I join a video call, "
    "like it heard my boss's voice and quit on the spot."
)
OUTPUT_PATH = "/output/entry.txt"


def verify_written():
    """Read the output back and assert it is byte-exact and in gate."""
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY, "output differs from ENTRY"
    assert len(raw) == len(ENTRY.encode("utf-8")), "byte length mismatch"
    assert 1 <= len(text) <= 180, "gate: must be 1-180 characters"
    assert text.strip(), "gate: must not be only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    print(f"verified: {len(text)} chars / {len(raw)} bytes, single line")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    verify_written()


if __name__ == "__main__":
    main()
