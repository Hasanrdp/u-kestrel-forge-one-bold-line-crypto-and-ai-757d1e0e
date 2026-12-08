#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. The program is deterministic: it writes the same bytes
on every run, and it checks the output against its pinned hash and byte
count before writing, so a changed line fails loudly instead of silently
submitting something else.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space.
"""
import hashlib
import os

LINE = "In 2027, an AI agent will close a $100M acquisition entirely on-chain \u2014 negotiating, signing, and paying in crypto \u2014 without a single human approving the deal."

# Pinned expected output: LINE plus one trailing newline, as UTF-8 bytes.
EXPECTED_SHA256 = "c6056a6db2ec92426562a16dacf80194ce842150ea2c5f375f309bd6d4621980"
EXPECTED_BYTES = 164


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("prediction must be 1-200 non-blank characters")
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"byte count changed: {len(data)} != {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("output hash changed: refusing to write")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(data)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")


if __name__ == "__main__":
    main()
