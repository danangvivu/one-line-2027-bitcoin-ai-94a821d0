"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters, UTF-8).

The call (194 characters):
  Bitcoin likely ends 2027 at $81,666, twice the $40,833 Dec flush low,
  once AI agents pay each other in bitcoin on-chain and ETF buyers return
  post-Fed cut; void on a monthly close below $40,833.

Why this line (gate notes, Lessons 129 / 141 / 167 / 202):
  - Price is DERIVED in the sentence, not round: 2 x $40,833 = $81,666,
    where $40,833 is the 5 Dec 2026 flush low (Lesson 167: a round number
    with no calculation shown does not survive the screen).
  - Two dated micro reasons + one mechanism: (1) AI agents paying each
    other in bitcoin on-chain puts real settlement demand on the chain;
    (2) ETF buyers return after the Fed's December cut. One mechanism,
    not a defensive chain of three clauses (Lesson 141).
  - Invalidation with live tension: a monthly close below the $40,833
    flush low kills the thesis (Lesson 129 hard gate).
  - Rides WITH the live trend: spot ~$49,000 on 10 Dec 2026, +20% off
    the $40,833 low, 9 Dec close $49,342 -- no call against the 48h
    trend without a reversal mechanism (Lesson 129b).
  - Honestly hedged ("likely"), one line, 194 chars: short beats long
    once the twist is enough (Lesson 202).
"""

import os
import sys

ENTRY = (
    "Bitcoin likely ends 2027 at $81,666, twice the $40,833 Dec flush low, "
    "once AI agents pay each other in bitcoin on-chain and ETF buyers return "
    "post-Fed cut; void on a monthly close below $40,833."
)

# Anchors the entry derives from (10 Dec 2026, verified before the build):
#   flush low $40,833 (5 Dec 2026 wick), spot ~$49,000, 9 Dec close $49,342.
# The target is the flush low doubled, shown in the sentence itself.
FLUSH_LOW = 40833
TARGET = 81666
INVALIDATION = 40833

MAX_CHARS = 200


def check_entry(text):
    """Return a list of gate failures; empty means the line is submittable."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "bitcoin" not in text.lower():
        problems.append("entry does not name Bitcoin")
    if "2027" not in text:
        problems.append("entry does not name the 2027 horizon")
    if "agent" not in text.lower():
        problems.append("entry does not name AI agents")
    if TARGET != 2 * FLUSH_LOW:
        problems.append("target is not twice the flush low")
    if f"${TARGET:,}" not in text or f"${FLUSH_LOW:,}" not in text:
        problems.append("entry does not show the derived price and its anchor")
    if f"${INVALIDATION:,}" not in text.split("void", 1)[-1]:
        problems.append("invalidation level is missing after 'void'")
    return problems


def main():
    problems = check_entry(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate fail: {problem}", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
