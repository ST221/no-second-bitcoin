"""Entry for "AI Stocks or Bitcoin: One Line, One Year Out" on make.fun.

The call is AI stocks, and the witness is Bitcoin's own industry: miners with power and
buildings are turning them over to AI hosting. Second line for this contest; the first
took Bitcoin's side and placed 599th of 4,947 in the last blind round.

Revised after the first draft: the brief drops a line that does not name both assets, does
not cover 12 months or hedges, so the script tests for that and reads its file back.
"""

import os
import re
import sys

MOST = 180  # characters, from the gate
CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: when Bitcoin's own"
    " miners clear out their rigs to host AI, believe the movers."
)
HEDGES = {"might", "may", "could", "perhaps", "probably", "unless", "likely", "if"}


def objections(line):
    if not 1 <= len(line) <= MOST:
        yield f"{len(line)} characters, limit {MOST}"
    if line.splitlines() != [line]:
        yield "more than one line"
    call, colon, reason = line.partition(":")
    if not (colon and reason.strip()):
        yield "no reason after the call"
    for need in ("AI stocks", "Bitcoin", "12 months"):
        if need not in call:
            yield "the call does not say " + need
    hedged = HEDGES & set(re.findall(r"[a-z]+", line.lower()))
    if hedged:
        yield "hedges with " + ", ".join(sorted(hedged))


def main():
    against = "; ".join(objections(CALL))
    if against:
        sys.exit("no call written: " + against)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(CALL)
    with open(target, encoding="utf-8", newline="") as saved:
        if saved.read() != CALL:
            sys.exit("entry.txt differs from the call")


if __name__ == "__main__":
    main()
