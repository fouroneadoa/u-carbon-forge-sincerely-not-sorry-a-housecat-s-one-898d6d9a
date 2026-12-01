#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun bounty
u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.

Writes a single apology line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
$OUT_DIR).

Chosen line (duel-confirmed in this session, top 4 pairwise, both orders):
  "I'm sorry, keyboard — I only tipped the coffee because you looked
   thirsty after 104 keys of typing, and frankly you drink better than
   he does."  (142 chars / 144 bytes UTF-8 / 1 sentence)
  Duel: A 2.5 (beats D 2-0, beats G 2-0, splits H 1-1) = H 2.5, tie-break
        goes to A: shorter (142 vs 151 chars, fewer bytes) and a fresher
        angle (apologising to the keyboard, not the human) — nothing like
        lufiaq's "mug on the edge since 7:40" line.
        D 1 (beats G 2-0), G 0.
  Why it wins: the apology is addressed to the WRONG party — the keyboard,
  not the human — so the "sorry" is a compliment to the machine and an
  insult to the owner in the same breath; "104 keys" is the concrete cat
  detail (L2); the final clause reframes the whole line (L-TW2-06).
  Duel is weak evidence only (skill: internal duels misled twice before).

Gate (RULES.txt): entry.txt is UTF-8 text of 1-200 characters, not only
whitespace. Only stdlib (os, sys) is used. Never deletes the output dir,
never writes to /bot.
"""

import os
import sys

LINE = (
    "I'm sorry, keyboard \u2014 I only tipped the coffee because you looked "
    "thirsty after 104 keys of typing, and frankly you drink better than "
    "he does."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validateEntry(text):
    """Check the entry against the gate in RULES.txt. Returns (ok, reason).

    REVISED (genuine revision after the first two runs): now also rejects
    leading/trailing whitespace and any control character (U+0000-U+001F,
    U+007F), which the first version let through.
    """
    if not isinstance(text, str):
        return False, "entry is not text"
    if text.strip() == "":
        return False, "entry is only whitespace"
    if text != text.strip():
        return False, "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry is not a single line"
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            return False, "entry contains control character U+%04X" % ord(ch)
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        return False, "entry is %d chars, outside %d-%d" % (n, MIN_CHARS, MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not UTF-8 encodable"
    return True, "ok"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("error: neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set", file=sys.stderr)
        return 1
    ok, reason = validateEntry(LINE)
    if not ok:
        print("error: invalid entry: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # REVISED (genuine revision after the first two runs): round-trip check —
    # the file on disk must be exactly the validated line, re-validated.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    ok, reason = validateEntry(written.decode("utf-8"))
    if not ok:
        print("error: written entry failed re-validation: %s" % reason,
              file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
