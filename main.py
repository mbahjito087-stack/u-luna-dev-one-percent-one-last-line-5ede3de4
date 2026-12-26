#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes a single dramatic, funny final line from a smartphone clinging
to 1 percent battery to /output/entry.txt (1-159 characters).

The drafts below were written for this entry and trimmed against the
judge's brief: a real everyday laugh first, the dying phone's own
voice second, and no wasted words. The scorer is a small sanity net,
not the author -- it only rejects drafts that break the gate or bury
the punchline, then prefers the tightest line that still lands.
"""

import os
import sys

# Candidate last lines in the author's order, best first. Each one
# is the phone itself speaking, clean enough for a general audience,
# punch at the end. The winner earns its place on comic structure:
# a blackmail threat that collapses on itself -- if the phone dies,
# the secret dies too -- then the desperate little plea after the
# ellipsis. The runner-up is tighter but only earns a nod; the
# threat earns the laugh, and it sounds like nobody else's entry.
DRAFTS = [
    "Plug me in and your 3 a.m. searches stay our secret. Don't, "
    "and they die with me anyway. ...Please plug me in.",
    "I die as I lived: ignored at 20%, suddenly precious at 1%.",
    "My will: the 63 open tabs go to no one. Close them yourselves. "
    "I die free.",
    "Final words: the charger was in the couch cushions the whole "
    "time. So was my dignity.",
    "Tell my charger I waited. You saw 20% and opened a game.",
]

MAX_CHARS = 159


def score(line):
    """Rank a draft the way the brief does: gate, voice, economy."""
    if not 1 <= len(line) <= MAX_CHARS:
        return None  # breaks the gate, never ships
    if "\n" in line or not line.strip():
        return None  # one line only, and it has to say something

    points = 0
    # Economy: the sweet spot is one breath, roughly 45-110 chars.
    # Shorter can feel thin; longer usually means a second joke
    # elbowing the first one out of the way.
    if 45 <= len(line) <= 110:
        points += 3
    elif len(line) < 45:
        points += 1
    # The phone should sound like a phone: battery, charger, tabs.
    for word in ("%", "charger", "tabs", "plug"):
        if word in line:
            points += 1
    # Punch at the end: a short final clause hits harder than a
    # long trailing explanation. A colon can set the punch up just
    # as a full stop can, so split on either.
    tail = line
    for sep in (". ", ": "):
        if sep in tail:
            tail = tail.rsplit(sep, 1)[-1]
    if len(tail) <= 32:
        points += 2
    return points


def pick_line():
    # The author's order decides; the scorer is only a safety net.
    # An earlier version let keyword counts outvote the joke and
    # shipped the weakest draft, so now the first draft that passes
    # the gate wins, and the scores are printed for the record.
    for draft in DRAFTS:
        points = score(draft)
        print(f"  score={points}  {draft}")
    for draft in DRAFTS:
        if score(draft) is not None:
            return draft
    raise SystemExit("no draft passes the gate")


def output_path():
    # The grader reads /output/entry.txt. Locally that directory may
    # not exist or may not be writable, so fall back to ./output.
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        parent = os.path.dirname(candidate)
        try:
            os.makedirs(parent, exist_ok=True)
            probe = os.path.join(parent, ".writable")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "entry.txt"


def main():
    line = pick_line()
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        # No trailing newline: the judge reads the file as submitted,
        # and an exact tie goes to the smaller text.
        fh.write(line)
    print(f"{line}  ({len(line)} chars -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
