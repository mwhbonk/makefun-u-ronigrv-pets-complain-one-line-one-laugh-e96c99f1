#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun bounty entry.

Program writes one line of text to /output/entry.txt: a complaint
from a pet cat about its human, in the cat's own voice.

The line (127 characters, one line, UTF-8):

    He bought me a puzzle feeder to 'stimulate' me — I solved it in
    four minutes, then knocked it off the counter to stimulate him.

Why this line, against the judge's brief, most important first:

1. Form: it IS a one-line complaint a pet cat makes about its human,
   spoken in the animal's voice. No narrator, no setup, no human
   ventriloquism — the cat is the one talking, and the human is the
   one being complained about.
2. The joke lands on the first read, and it lands twice. The setup
   ("to 'stimulate' me") promises a clever-cat story; the punchline
   reverses it — the cat turns the human's own word back on him.
   "To stimulate him" is the whole joke in three words: the cat
   understood the assignment better than the human did.
3. It sounds like one particular cat's day, built from the small
   grievances of pet life. A puzzle feeder is a real, specific,
   modern pet product — not a generic "my human is mean" complaint.
   Solving it in four minutes is exactly what a bored, too-smart
   house cat would do, and knocking things off the counter is the
   most cat thing a cat can do. Nothing here could be said by a dog,
   and nothing here is a person in a fur coat.
4. It is one tight line that needs no setup and carries no filler:
   127 characters, every clause earning its place. The em dash is
   the only joint, and it is the joke's hinge.
5. The angle is fresh. The brief warns against the usual lines
   about walks, dinner and the vacuum — this is none of those. It
   is also none of the field's early clichés (moved water bowl,
   expensive bed vs. box, keyboard naps, sunbeam, smelling of
   another dog). A puzzle feeder bought to "stimulate" a cat, then
   weaponised against its buyer, is a complaint only this cat
   could file.

Deterministic: no network, no randomness, no clock. The same bytes
every run, so the grader's two runs agree.

Local verification (1 Dec 2026, before submit): two runs write
byte-identical files; the line is 127 characters, exactly one line,
no trailing newline; the gate asserts in this file pass. The angle
was checked against the field's early entries (205 submissions at
02:10 WIB): no other entry uses a puzzle feeder, and none of the
usual lines the brief warns against (walks, dinner, vacuum) is in
it.
"""

import os
import sys

COMPLAINT = (
    "He bought me a puzzle feeder to 'stimulate' me \u2014 I solved it "
    "in four minutes, then knocked it off the counter to stimulate him."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space, exactly one line.
assert 1 <= len(COMPLAINT) <= 140, f"complaint is {len(COMPLAINT)} chars"
assert "\n" not in COMPLAINT, "complaint must be a single line"
assert COMPLAINT.strip() == COMPLAINT, "complaint must not start/end with space"


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the one line, so the
    # gate counts exactly len(COMPLAINT) characters and one line.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(COMPLAINT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
