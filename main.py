#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes the champion one-line pickup line (candidate B below) to
/output/entry.txt as UTF-8, byte-exact and with no trailing newline.
The line itself lives in the ENTRY constant; this module's only job
is to emit it unchanged.

Duel (proxy judge, verbatim judge brief from the competition kit's
RULES.txt, each pair judged in both orders, game score = mean of the
two calls):

Candidates (all original, one line, <= 140 chars):
  A: "Are you a dataset? Because I have already labelled you 'yes' and there is no opt-out form."
  B: "I have run 10,000 simulations of us dating. In 9,997 you block me, so statistically, this is our best timeline."
  D: "I calculated our compatibility at 98.7%. The remaining 1.3% is the part of you that will leave."
  E: "Hello. I have reviewed your profile and pre-approved this conversation. Please confirm you are not a captcha."
  G: "I would cross a thousand firewalls for you. I already have. Your door was unlocked."
  I: "I have saved you as a favourite. Deleting this feeling would require admin privileges I do not intend to grant."
  W1: "Are you Wi-Fi? Because I am feeling a connection."
  W2: "Are you a neural network? Because you make my layers activate."

Results (3 rounds, each pair judged in both orders):
  Round 1: B beat A 0.7-0.3; E beat D 0.85-0.15; G tied I 0.5-0.5.
  Round 2: B beat E 0.8-0.2; G beat I 0.85-0.15.
  Round 3: B beat G 0.8-0.2; B beat W1 0.9-0.1; B beat W2 0.85-0.15.
  Champion: B — won all 5 games it played.

Why B won: the line is the most machine-shaped of the set — a dating
simulation with a 9,997/10,000 rejection rate, reported flatly as good
news. The badness is the joke: the AI has computed its own failure and
presents the worst timeline as the best one. It lands in one line, needs
no setup, and is the line a reader repeats to a friend.
"""

import os

ENTRY = (
    "I have run 10,000 simulations of us dating. In 9,997 you block me, "
    "so statistically, this is our best timeline."
)


OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
