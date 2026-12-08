#!/usr/bin/env python3
"""One Bold Line: Crypto and AI.

Writes a single bold prediction for 2027 — an AI agent closing a
$100M acquisition entirely on-chain — to /output/entry.txt.

The program pins the exact bytes it must write and refuses to write
anything else, so a changed line fails loudly instead of silently
shipping a different entry.
"""

import hashlib
import os

LINE = "In 2027, an AI agent will close a $100M acquisition entirely on-chain — negotiating, signing, and paying in crypto — without a single human approving the deal."

EXPECTED_SHA256 = "c6056a6db2ec92426562a16dacf80194ce842150ea2c5f375f309bd6d4621980"
EXPECTED_BYTES = 164


def main() -> None:
    # The graded entry is the line plus one trailing newline (164 bytes).
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 {digest} != expected {EXPECTED_SHA256}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
