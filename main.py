"""Umbrella excuse, entry three: the rain-bowl defence.

The brief asks for one shameless sentence, at most two hundred
characters, spoken by the umbrella itself after a hundred harmless
drizzles and one genuine storm. My assigned angle differs from the
usual snapped-rib and cowardice jokes: this umbrella insists it never
broke at all, it deliberately inverted into a bowl to collect rain
for something thirstier than its owner, or else hides behind weather
bureaucracy. Six drafts were weighed by hand against the judge's
published taste for a comic premise, a specific everyday detail, a
punchline that lands inside the same line, and a tone that stays
almost reasonable while being completely shameless.

Draft one turned the canopy upward for a wilting fern at a bus stop
and blamed the owner for expecting a plant to manage a watering can.
Draft two became a drinking bowl for a stray dog under an awning,
pointing out that the dog owned neither bottle nor coat. Draft three
pleaded a drizzle-only permit and claimed the storm had upgraded
itself without filing the proper forms. Draft four collected water
for pavement weeds and suggested a nine o'clock meeting could survive
one honest shower. Draft five served a thirsty terrier by a hydrant
that at least thanked the umbrella with its eyes. Draft six clocked
in for light showers and refused overtime for a sideways storm with
hail ambitions.

The fern won. A dog invites sympathy the umbrella has not earned,
and the permit jokes, however tidy, sit in a crowded office-humour
cluster. The fern is oddly specific, the bus stop grounds the scene,
the watering can supplies the almost-logical mechanism, and the
closing jab at the owner's wet shoes keeps the voice petty rather
than noble. The umbrella is not apologising; it is presenting a
charitable act as proof that the soaked human is the unreasonable
one, which is exactly the shameless register the brief rewards.
"""

import os

ENTRY = (
    "I didn't break, I flipped upward to catch rain for the wilting "
    "fern by the bus stop, since it has no hands for a watering can "
    "and, unlike you, never complained about wet shoes."
)


def main() -> None:
    """Write the single-sentence excuse to the grader output folder."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
