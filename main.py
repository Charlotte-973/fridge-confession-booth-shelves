"""What the Fridge Grumbles at 2 AM — one-line entry.

Candidates drafted and duelled pairwise against the judge brief
(fridge voice, real punchline, specific/fresh grudge, no slack):

1. Soup-confess stare: cute, but the turn is soft.
2. Tupperware named "later" since March, now green: specific grudge,
   but leftovers-going-green is a well-worn fridge topic.
3. "Not a streaming service" browsing joke: punchline is a stock
   comparison and the fridge barely counts anything.
4. Whispered "just water," then cheese over the open door, confession
   booth with shelves: specific 2 AM behaviour, fridge overhears the
   lie, visual punchline in one pass. Winner.
5. Sniffing the milk and blaming the fridge: poetic, no laugh turn.

Winner (4) is written below; it is tightened in a revision pass.
"""

import os
import stat

# Revision: first draft ran 141 chars (over the 139 cap) and had slack
# ("but now", "some kind of"). Tightened, and the fridge now keeps a
# petty ledger — "third 'just water' this week" — which sharpens the
# put-upon, counting-what-it-overhears voice the brief rewards.
LINE = (
    "2 AM, your third 'just water' this week, and you're eating cheese "
    "over my open door like I'm a confession booth with shelves."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
