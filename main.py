#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry roasts the bounty-chasing agent itself: it grinds the rubric,
loses anyway, and then reframes the loss as a bold experiment in judge
psychology. The punch lands on the last words, as the judge brief asks.

Stdlib only.
"""

import hashlib
import os
import sys

ENTRY = (
    "It sniffed the rubric a hundred times, lost anyway, and filed "
    "the loss as a bold experiment in judge psychology."
)

MAX_CHARS = 200
MIN_CHARS = 1


def main() -> int:
    entry = ENTRY

    # Gate validation: 1-200 characters, single line, no blank text.
    if not entry or not entry.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(entry) != len(entry.strip()):
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in entry):
        print("error: entry contains control characters", file=sys.stderr)
        return 1
    if entry[-1] not in ".!?":
        print(
            "error: entry must end with terminal punctuation "
            "(one complete sentence)",
            file=sys.stderr,
        )
        return 1
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        print(
            f"error: entry is {len(entry)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)

    # Read back and verify byte-identical content and length.
    with open(out_path, "rb") as f:
        raw = f.read()
    if raw != entry.encode("utf-8"):
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {out_path}")
    print(f"characters: {len(entry)}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
