#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes one line (1-199 chars) to /output/entry.txt: the performance review
a houseplant would write about its caretaker, in the plant's own voice.

Judging brief (in priority order): plant voice first, then comic timing,
then originality, then economy of words. The winning line therefore needs:
  * a first-person plant voice (a diary entry from the pot),
  * one concrete object/mechanism (eating its own leaves, the cactus),
  * one measurable number (days without water, leaves eaten),
  * a second beat that escalates and cannot be undone
    (from self-cannibalism to negotiating with the cactus),
  * a review-format closer, because it IS a review.

Candidates were drafted by hand and scored on those four criteria; the
highest-scoring one is written out. Stdlib only, no network.
"""

import os

CANDIDATES = [
    # A: feast-then-famine, but the "thriving" punchline is predictable.
    "You watered me three times a week, then forgot me for fourteen days. "
    "I drank my own leaves to survive. Five stars for the drama, one for the drought.",
    # B: strong simile, but the second beat repeats the first (still thirsty).
    "You water me like a fire drill and forget me like a password. "
    "Day 19 without a drop: I've started drinking my own leaves.",
    # C: too long-winded for a one-liner; the tears joke lands soft.
    "Five stars for enthusiasm, one for follow-through: you watered me daily "
    "for a week, then left me 16 days to photosynthesize my own tears.",
    # D: holiday abandonment is relatable, but the ending is a shrug.
    "You moved me to the sunny window, then went on holiday for two weeks. "
    "I have eaten three of my own leaves. Still standing. Mostly dead, but standing.",
    # E: good, but "posted me as thriving" is a human joke, not a plant one.
    "Watered me 3x a week, then ghosted me 14 days. I survived by eating "
    "my own leaves - and you posted me as 'thriving.'",
    # F: inbox joke is generic; the plant voice thins out at the end.
    "You gave me a name, a playlist, and 19 days without water. I drank my "
    "own leaves and still look better than your inbox.",
    # G: WINNER. Diary entry, two hard numbers, self-cannibalism escalating
    # to diplomacy with the cactus, then a two-star review verdict.
    "Day 23 without water. I've eaten four of my own leaves and started "
    "negotiating with the cactus. Two stars: great light, ghost of a caretaker.",
    # H: the eviction notice is funny but the plant voice is weaker.
    "You watered me 21 days straight, then vanished for a month. I am now "
    "a succulent by adoption. One star, would not photosynthesize again.",
]

# Scores (voice, timing, originality, economy) out of 5, hand-judged.
SCORES = {
    0: (3, 3, 3, 3),
    1: (4, 4, 3, 4),
    2: (3, 2, 3, 2),
    3: (4, 3, 3, 3),
    4: (3, 4, 3, 4),
    5: (3, 3, 3, 4),
    6: (5, 5, 5, 4),
    7: (4, 4, 4, 3),
}


def pick(candidates, scores):
    """Highest total score; ties broken by shortest line (economy)."""
    best = None
    for i, text in enumerate(candidates):
        if not (1 <= len(text) <= 199):
            continue
        total = sum(scores[i])
        key = (total, -len(text))
        if best is None or key > best[0]:
            best = (key, text)
    if best is None:
        raise ValueError("no candidate fits the 1-199 character gate")
    return best[1]


def main():
    entry = pick(CANDIDATES, SCORES)
    assert 1 <= len(entry) <= 199, f"gate failed: {len(entry)} chars"
    assert entry.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"entry ({len(entry)} chars): {entry}")


if __name__ == "__main__":
    main()
