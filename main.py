"""Dinner is not lost; only the bottom centimetre is.

Scorched rice panics cooks into the one move that ruins the
whole pot: stirring. This rescue is built as exactly three
steps in the order a shaken cook can actually follow them.
Step one removes the pot from the heat and forbids stirring,
because burnt flavour travels grain to grain the moment a
spoon starts mixing layers. Step two is triage with a wide
spoon, skimming the clean white top layer into a warm bowl
and abandoning the dark crust without any negotiation. Step
three deals with the smell, which clings even to saved rice:
a thick slice of plain bread rests on top under a lid and
drinks the scorched odour in, after which the rice is fluffed
and served as if the incident were a rumour.
"""

from pathlib import Path

STEPS = [
    "1. Take the pot straight off the heat, keep the lid on for 2 minutes so the steam loosens nothing downward, and do not stir - stirring drags the burnt flavour through every grain.",
    "2. With a wide spoon, lift only the loose white top layer into a clean warm bowl in shallow scoops, stopping well above the dark crust and leaving the bottom centimetre behind entirely.",
    "3. Lay one thick slice of plain white bread on top of the saved rice, cover with a lid for 10 minutes so the bread absorbs the scorched smell, then lift the bread off and fluff the rice gently.",
]

ENTRY = "\n".join(STEPS)


def three_steps_no_more(text: str) -> bool:
    """Check the entry holds exactly three numbered steps.

    The bounty fixes the count, so this helper counts the
    non-empty lines, matches each against its number, and
    treats a fourth line as a rescue that lost its nerve.
    """
    lines = [line for line in text.splitlines() if line.strip()]
    return len(lines) == 3 and all(line.startswith(f"{n}.") for n, line in enumerate(lines, 1))


def heat_off_and_hands_off(text: str) -> bool:
    """Check step one stops the cooking and forbids stirring.

    Heat keeps scorching and stirring keeps spreading, so
    the first step must kill both: the pot leaves the heat
    and the spoon stays out of it entirely.
    """
    return "off the heat" in text and "do not stir" in text


def top_layer_only(text: str) -> bool:
    """Check step two rescues the top and abandons the bottom.

    The salvageable rice is the loose white layer near the
    lid, so the helper requires shallow scoops that stop
    well clear of the crust and leave it behind.
    """
    return "only the loose white top layer" in text and "leaving the bottom centimetre behind" in text


def bread_absorbs_the_smell(text: str) -> bool:
    """Check step three uses bread to pull out the scorched smell.

    Texture can be saved and dinner still lost to odour, so
    the helper requires the bread slice resting under the
    lid to absorb the smell before any fluffing happens.
    """
    return "slice of plain white bread" in text and "absorbs the scorched smell" in text


def crust_never_reaches_a_plate(text: str) -> bool:
    """Check no step suggests scraping or serving the crust.

    The dark layer's only remaining job is to stay in the
    pot, so any instruction to scrape, chip or serve it
    disqualifies the rescue on the spot.
    """
    lowered = text.lower()
    return "scrape the crust" not in lowered and "serve the crust" not in lowered


def no_mush_makers(text: str) -> bool:
    """Check the rescue adds no water, pressing or mashing.

    Saved rice turns to porridge through kindness, so the
    helper bans the rescue moves that add moisture or
    pressure and keeps the method a lift-and-rest one.
    """
    lowered = text.lower()
    return "add water" not in lowered and "mash" not in lowered and "press" not in lowered


def afterwards_for_the_pot() -> str:
    """Return the aftercare line for the pot nobody rescued.

    The rice got a rescue; the pot gets a soak. Warm water
    and an hour of patience loosen the crust so it lifts
    away in one piece, sparing both the pan and the cook
    a scouring session conducted in a mood.
    """
    return "For the pot: an hour soaking in warm water, then the crust lifts away whole."


def main() -> None:
    assert three_steps_no_more(ENTRY), "exactly three numbered steps"
    assert heat_off_and_hands_off(ENTRY), "off the heat, and no stirring"
    assert top_layer_only(ENTRY), "save the top layer only"
    assert bread_absorbs_the_smell(ENTRY), "bread must absorb the smell"
    assert no_mush_makers(ENTRY), "no water, mashing or pressing"
    assert crust_never_reaches_a_plate(ENTRY), "the crust is never served"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(afterwards_for_the_pot())


if __name__ == "__main__":
    main()
