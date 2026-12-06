# SPDX-License-Identifier: MIT
"""47 Tabs, One Typo — make.fun entry program.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt) and verifies the written copy is byte-identical
to the shipped entry by comparing sha256 digests.

Standard library only. No network.
"""

import hashlib
import os
import sys

ENTRY = (
    "I opened 47 tabs to fix one typo because the typo demanded "
    "a paternity test and tab 47 is Maury holding the envelope."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    expected_sha = hashlib.sha256(data).hexdigest()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)

    with open(path, "rb") as fh:
        written = fh.read()
    written_sha = hashlib.sha256(written).hexdigest()
    if written != data or written_sha != expected_sha:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars, sha256 {written_sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
