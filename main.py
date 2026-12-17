#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send - make.fun entry.

Writes the final entry text to MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then reads it back and verifies it
byte-for-byte against the embedded text, the 1-1000 character
gate, and the required section fragments.
"""

import os
import sys
from pathlib import Path

ENTRY = """SUBJECT (pick 1):
[Asset]: 3 fixes for [goal]
One snag on your [Asset]
Is [detail] costing you [outcome]?

EMAIL:
Hi [Name] — your [job post/changelog/pricing page] says [verbatim detail]. That likely leaves [audience] unsure how to [key action].
3-line teardown:
1. [Observed detail] → [likely cost].
2. [Missing step] → [specific fix].
3. [Small test] → [signal to watch].
Proof (delete if none): [similar team] used fix 2 and saw [metric] in [timeframe].
Want the 1-pager? Reply "send" — no call needed.
[Your name], [Role], [Company]

FOLLOW-UP (3-4 days, same thread):
Hi [Name] — one more on [Asset]: [new observation]. If [friction] matters now, [Product] helps by [plain mechanism]. Reply "send" for the teardown, or "close" and I will.
[Your name]

20-SEC GUIDE:
Quote one real detail; tie to a plausible cost; don't invent goals. Fix works without [Product]; name it only in the follow-up. Replace every bracket; delete anything unverified.
"""

REQUIRED_FRAGMENTS = ("SUBJECT", "EMAIL", "FOLLOW-UP", "20-SEC GUIDE")
MIN_CHARS = 1
MAX_CHARS = 1000


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> int:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    read_back = target.read_bytes()
    if read_back != data:
        print("error: read-back bytes differ from entry", file=sys.stderr)
        return 1

    text = read_back.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"error: entry length {len(text)} outside gate", file=sys.stderr)
        return 1

    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            print(f"error: missing fragment {fragment}", file=sys.stderr)
            return 1

    if not text.endswith("\n") or text.endswith("\n\n"):
        print("error: entry must end with exactly one newline", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(text)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
