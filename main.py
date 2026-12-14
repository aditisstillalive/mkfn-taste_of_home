"""Taste of Home: one home recipe line, a named dish and the one trick that makes it taste like home.

Eight drafted angles live in CANDIDATES; PICK names the one that lands on one reading.
main() checks the gate (1..200 characters) and writes it to /output/entry.txt.
"""
import os

OUT_DIR = "/output"
CHAR_CAP = 200

CANDIDATES = [
    "Nan's grilled cheese: mayo on the outside, not butter, so the crust crackles gold and the cheddar oozes; she called it butter for 30 years till we found the jar.",
    "Mum's fried rice only tastes like home if the rice is yesterday's, so she still cooks double 'by accident' every Sunday.",
    "Tomato soup gets a spoon of sugar and a cold knob of butter stirred in at the end, the way Dad does it while swearing he never measures.",
    "Garlic fried rice: day-old rice, a whole head of garlic fried gold in lard, and Lola's rule that nobody stirs until it crackles.",
    "Mac and cheese with one spoon of mustard, baked till the edges go crunchy; the corner pieces have caused actual fights.",
    "Roast potatoes: parboil 10 minutes, shake them rough in the pan, then into spitting-hot dripping at 220°C; shaking the pan is Grandad's only job and he trains for it.",
    "Scrambled eggs pulled off the heat a minute early with a cold knob of butter, exactly how Dad makes them and exactly why he's late every morning.",
    "Banana bread only works with bananas so black the house thinks we've given up on them.",
]
# Pick 0: one trick (mayo, not butter), crust and ooze on the page, and the joke is the
# family's own reveal. The roast-potato draft (5) read as a three-step list.
PICK = 0


def main() -> None:
    line = CANDIDATES[PICK].strip()
    assert 0 < len(line) <= CHAR_CAP, f"{len(line)} chars over the {CHAR_CAP} cap"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
