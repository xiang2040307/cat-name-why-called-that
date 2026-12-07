#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text -- the cat's name and the real reason
behind it -- to /output/entry.txt, as the bounty requires.
"""
import os
import stat

LINE = (
    "Professor Biscuit, because he kneads the sofa like dough every night "
    "at 3 a.m., purring loud enough to wake the flat -- and still expects "
    "breakfast on time."
)


def main() -> None:
    text = LINE.strip()
    chars = len(text)
    if not 1 <= chars <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {chars}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit(f"entry.txt mode must be 0644, got {oct(mode)}")
    raw = open(path, "rb").read()
    if len(raw) != len(text.encode("utf-8")):
        raise SystemExit("byte length does not match UTF-8 encoding of the line")
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    print(f"wrote {len(back.encode('utf-8'))} bytes, {chars} chars to {path}")


if __name__ == "__main__":
    main()
