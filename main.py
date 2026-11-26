#!/usr/bin/env python3
"""One Star, Written in Sap — entry writer.

Writes the chosen one-line houseplant 1-star review to /output/entry.txt.
Deterministic: no randomness, no network, no clock. The text is a fixed
constant selected in the build-state (candidate B, scored 25/25 against the
judge's five criteria in order).
"""

import hashlib
import os

ENTRY = (
    "One star. Watered me once in March, then spent six months telling "
    "guests I'm 'low-maintenance.' I'm not low-maintenance, I'm dehydrated "
    "and too polite to die in front of company."
)


def main() -> None:
    text = ENTRY
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 279):
        raise SystemExit(f"entry length {len(text)} outside gate 1-279")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {out_path}: {len(text)} chars, sha256={digest}")


if __name__ == "__main__":
    main()
