"""Entry for "AI Stocks or Bitcoin: One Line, One Year Out" on make.fun.

The call is Bitcoin. The reason is competition: progress in AI helps the
next lab as much as the leader, while Bitcoin's supply rule has no rival
that can be engineered into being the same asset.

Revised after the first draft: the brief drops any line that does not
name both assets or that hedges, so the script now refuses to write one.
"""

import os
import sys

MOST = 180  # characters, from the gate
CALL = (
    "Over the next year Bitcoin outperforms AI stocks: every AI"
    " breakthrough arms a rival, and no genius in any lab can invent"
    " a second Bitcoin."
)
HEDGES = ("might", "may", "could", "perhaps", "probably", "unless", "likely")


def objection(line):
    """Returns the first rule the line breaks, or an empty string."""
    if not 1 <= len(line) <= MOST:
        return "%d characters, limit %d" % (len(line), MOST)
    if len(line.splitlines()) != 1:
        return "more than one line"
    for asset in ("AI stocks", "Bitcoin"):
        if asset not in line:
            return "does not name " + asset
    words = line.lower().replace(",", " ").replace(":", " ").split()
    for hedge in HEDGES:
        if hedge in words:
            return "hedges with " + hedge
    return ""


def main():
    reason = objection(CALL)
    if reason:
        sys.exit("no call written: " + reason)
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
