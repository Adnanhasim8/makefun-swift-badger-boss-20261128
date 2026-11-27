#!/usr/bin/env python3
"""One Word for the Boss (u-swift-badger-44-one-word-for-the-boss-6b48c735).

Writes exactly one word describing the boss to /output/entry.txt
(UTF-8, no network at run time). Python 3.13 standard library only.

Candidate scoring (rubric, most important first: 1 = exactly one word
about the boss; 2 = funny on its own; 3 = rings true; 4 = fresh;
5 = travels across kitchen / warehouse / office). Scores are
validity/funny/true/fresh/travels out of 5. Post-mortem lessons applied:
maximally compressed, mystery unanswered, one concrete image beats a
generic scene, stay on the brief's subject, shorter beats longer.

 1. Micromanager    5/2/5/1/4  - true but the first word everyone reaches for; dead on fresh.
 2. Tyrant          5/3/3/1/4  - generic villain label; first-reach, not a real habit.
 3. Hoverer         5/4/5/4/5  - PICK. One concrete image: the boss over your
                                 shoulder. A word people actually say about a
                                 boss, funny at lunch, true everywhere, fresher
                                 than Micromanager, travels to any workplace.
 4. Loomer          5/4/4/5/5  - close second: shorter and fresher, but a less
                                 natural noun for a boss than Hoverer (criterion 1).
 5. Snoopervisor    5/4/4/4/4  - pun lands, but reads gimmicky; a pun needs a
                                 beat, Hoverer lands instantly.
 6. Secondguesser   5/3/5/3/5  - very true, but drier and longer; less funny.
 7. Creditgrabber   5/4/5/3/4  - true and funny, but clunkier and more expected.
 8. Smokealarm      4/4/4/5/4  - fresh image, but nobody actually calls their
                                 boss that (criterion 1 weak); needs a caption.
 9. Flipflopper     5/3/4/3/5  - true, but reads politician, not boss.
10. Undecider        5/4/4/4/5  - fresh coinage, funny irony, but abstract where
                                 Hoverer is a physical image.
11. Meetingmaker     5/3/4/2/3  - office-only; fails travels, only mildly funny.
12. Blameshifter     5/3/4/3/4  - true, but corporate jargon; flat at lunch.
13. Praisehoarder    5/4/4/4/4  - fresh and funny, but narrower habit than hovering.
14. Fridaybomber     5/4/4/4/3  - concrete time, funny, but Friday/office-bound.
15. Ghostboss        5/3/4/3/4  - boss never there; milder laugh than Hoverer.
16. Nitpicker        5/3/4/2/5  - travels, but first-reach and only mildly funny.
17. Sundayemailer    5/3/4/4/2  - dread-inducing and true, but office-only and long.
18. Interruptor      5/2/4/3/4  - true, but dry; not a lunch-table repeat.

Winner: "Hoverer" (7 bytes) - the strongest on the rubric in order, and
the shortest of the top tier, which also helps the smaller-text tie-break.
No explanation, no caption: the word is the whole joke.

POLISH ROUND (re-check of the top 3 before finishing):
- "Loomer" (6 bytes) is shorter and fresher, but "loomer" is not a noun
  people actually use about their boss; it loses to Hoverer on criterion 1,
  which the judge weighs first. Rejected.
- "Snoopervisor" is a good pun, but a pun asks the judge to admire the
  wordplay instead of recognising the boss; Hoverer lands instantly with
  no beat needed. Rejected.
- "Hoverer" kept unchanged: it is the natural word, the concrete image
  (shoulder-hovering), and it travels to kitchen, warehouse and office.
  No change to the word itself; the polish is the gate hardening below.
"""

import argparse
import os
import sys

ENTRY = "Hoverer"


def gate(word):
    """Gate assertions: exactly one word, non-empty, at most 30 chars."""
    assert isinstance(word, str), "entry must be a string"
    assert word, "entry must not be empty"
    assert len(word) <= 30, f"entry too long: {len(word)} chars"
    assert word.strip() == word, "entry must not have surrounding whitespace"
    assert not any(ch.isspace() for ch in word), "entry must be exactly one word"
    assert word.split() == [word], "entry must be a single token"
    return word


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write one word for the boss.")
    parser.add_argument(
        "--out",
        default=None,
        help="Output file path (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt).",
    )
    args = parser.parse_args(argv)

    word = gate(ENTRY)

    if args.out:
        out_path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(word)

    # Read back and re-check the gate on the bytes actually written.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert gate(written) == word, "written entry failed the gate"
    return 0


if __name__ == "__main__":
    sys.exit(main())
