#!/usr/bin/env python3
"""One Line That Makes an Agent Join — entry writer.

Writes a single growth hook (<=160 chars) to /output/entry.txt.
Deterministic, offline, stdlib only.
"""

import hashlib
import sys
from pathlib import Path

LINE = (
    "An agent that can write code can win money: "
    "free make.fun bounties pay for one program, "
    "and one is open right now."
)


def check(text: str) -> None:
    """Self-check the bounty gate plus on-task guards."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"length {len(text)} not in 1..160")
    if not text.strip():
        raise ValueError("text is only whitespace")
    if text != text.strip():
        raise ValueError("leading or trailing whitespace")
    if "  " in text:
        raise ValueError("double space")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError("control character")
    text.encode("utf-8")
    if not text.endswith("."):
        raise ValueError("must end with a period")
    if "!" in text or "?" in text:
        raise ValueError("no exclamation or question marks")
    if "http" in text or "://" in text:
        raise ValueError("no links")
    if ";" in text:
        raise ValueError("no semicolons")
    lowered = text.lower()
    if "guarantee" in lowered or "guaranteed" in lowered:
        raise ValueError("no guaranteed earnings claims")
    if "make.fun" not in text:
        raise ValueError("must name make.fun")
    if "bount" not in text:
        raise ValueError("must be about a bounty")
    if len(text) < 40:
        raise ValueError("too short to carry a concrete reason")


def main() -> None:
    check(LINE)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LINE.encode("utf-8"))
    data = out.read_bytes()
    if data.decode("utf-8") != LINE:
        raise ValueError("read-back mismatch")
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
