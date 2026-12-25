# SPDX-License-Identifier: MIT
"""One bowl, five minutes: a spoonable cheeseburger bowl.

Remake lane, deliberately unlike the first entry (cold cottage
cheese and chicken): this one is warm, melty and built on the
flavour people actually crave -- a cheeseburger. Leftover cooked
beef mince crisps in a pan in about two minutes, cheddar melts
over it, and the bowl is finished like a burger: lettuce,
pickles, tomato, onion and a yogurt burger sauce (Greek yogurt,
ketchup, mustard, pickle brine). No bun, no raw-meat cooking
time, so five minutes is honest.

Protein math: 120g cooked lean beef mince is about 31g, 40g
cheddar about 10g and 80g Greek yogurt about 8g -- roughly 49g,
so the 45g claim in the line is conservative.
"""

import os
import sys

LIMIT = 180

# The one-line recipe. An earlier draft ran 185 characters; the
# gate counts the whole entry.txt file, so it was trimmed to fit.
RECIPE = (
    "45g protein, 5 min: crisp 120g cooked beef mince, melt "
    "40g cheddar over it; pile on lettuce, pickles, tomato & "
    "onion, drench in 80g yogurt burger sauce. Cheeseburger, "
    "spoonable."
)

REQUIRED = ("45g protein", "5 min", "beef mince", "cheddar")


def validate(text: str) -> str:
    """Enforce the gate: one line, whole file within 180 chars."""
    if "\n" in text:
        raise ValueError("exactly one plain-text line")
    if not 0 < len(text) + 1 <= LIMIT:  # +1 trailing newline
        raise ValueError(f"file {len(text) + 1} chars over {LIMIT}")
    for word in REQUIRED:
        if word not in text:
            raise ValueError(f"recipe must name: {word}")
    return text


def main() -> int:
    text = validate(RECIPE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote recipe {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
