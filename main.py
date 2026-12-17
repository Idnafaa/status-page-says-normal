#!/usr/bin/env python3
"""A production outage alert in exactly three words, plus the reason.

Form is judged before humour, so the alert is stored as a tuple of
words: if a fourth word ever sneaks in, the length check below fails
loudly instead of quietly breaking the brief. The parenthetical carries
the joke — every dashboard is red while the public status page keeps
insisting that all systems are normal.
"""

import os
from pathlib import Path

ALERT_WORDS = ("Everything", "Is", "Red")
PARENTHETICAL = "the status page still says 'all systems normal'"

MAX_CHARS = 140  # bounty gate: entry.txt holds 1-140 characters


def alert() -> str:
    """Join the three alert words and attach the reason in brackets."""
    return " ".join(ALERT_WORDS) + f" ({PARENTHETICAL})"


def assert_form(text: str) -> None:
    """Enforce three words, one parenthetical, and the character gate."""
    if len(ALERT_WORDS) != 3:
        raise SystemExit(f"alert has {len(ALERT_WORDS)} words; the brief wants three")
    if not text.endswith(")") or " (" not in text:
        raise SystemExit("the reason must sit in a closing parenthetical")
    if "\n" in text:
        raise SystemExit("alert must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"alert is {len(text)} chars; gate is 1-{MAX_CHARS}")


def output_directory() -> Path:
    """Harness variable first, plain variable second, /output last."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.getenv(name, "").strip()
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    text = alert()
    assert_form(text)
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {destination} ({len(text)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
