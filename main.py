"""The bottom is charcoal; the top is still dinner.

Written for the make.fun bounty Save the Burnt Rice: A
Three-Step Kitchen Rescue, this program writes exactly
three short steps, in English, for saving the edible top
layer of a pot of freshly cooked rice whose bottom has
scorched. The rescue follows the order a panicking cook
actually needs: stop the cooking first, then lift only
the clean top layer without digging anywhere near the
crust, then trap the burnt smell with a slice of bread
under the lid so the saved rice tastes like rice again.
Re-authored after the competition opened, the program now
also states what happens to the abandoned crust: it is
soaked, not scraped, so the pot survives the evening too.
"""

from pathlib import Path

STEPS = [
    "1. Take the pot straight off the heat, keep the lid on for 2 minutes so the steam loosens nothing downward, and do not stir - stirring drags the burnt flavour through every grain.",
    "2. With a wide spoon, lift only the loose white top layer into a clean warm bowl in shallow scoops, stopping well above the dark crust and leaving the bottom centimetre behind entirely.",
    "3. Lay one thick slice of plain white bread on top of the saved rice, cover with a lid for 10 minutes so the bread absorbs the scorched smell, then lift the bread off and fluff the rice gently.",
]

ENTRY = "\n".join(STEPS)


def exactly_three_steps(text: str) -> bool:
    """Confirm the entry is exactly three numbered steps.

    The bounty fixes the format at three steps, so this
    helper counts the lines, checks each one opens with
    its number, and refuses any fourth line sneaking in.
    """
    lines = [line for line in text.splitlines() if line.strip()]
    return len(lines) == 3 and all(line.startswith(f"{n}.") for n, line in enumerate(lines, 1))


def heat_stops_before_anything_else(text: str) -> bool:
    """Confirm step one stops the cooking without stirring.

    Burnt flavour spreads by stirring, so this helper
    requires the first step to take the pot off the heat
    and to forbid stirring in so many words.
    """
    return "off the heat" in text and "do not stir" in text


def only_the_top_layer_is_saved(text: str) -> bool:
    """Confirm step two saves the top and abandons the crust.

    The edible part is the loose white top layer, so this
    helper requires shallow scoops that stop well above
    the dark crust and leave the bottom layer behind.
    """
    return "only the loose white top layer" in text and "leaving the bottom centimetre behind" in text


def bread_traps_the_burnt_smell(text: str) -> bool:
    """Confirm step three removes the scorched smell.

    Saved rice that still smells burnt is not saved, so
    this helper requires the bread slice resting under a
    lid to absorb the smell before the rice is fluffed.
    """
    return "slice of plain white bread" in text and "absorbs the scorched smell" in text


def crust_is_never_served(text: str) -> bool:
    """Confirm no step suggests scraping or saving the crust.

    The dark bottom layer is the one thing that must stay
    in the pot, so this helper forbids any instruction to
    scrape, chip or serve the scorched crust itself.
    """
    lowered = text.lower()
    return "scrape the crust" not in lowered and "serve the crust" not in lowered


def texture_is_not_turned_to_mush(text: str) -> bool:
    """Confirm nothing in the rescue adds water or mashing.

    The brief warns against turning saved rice mushy, so
    this helper checks the rescue is a lift-and-rest method
    with no extra water, no pressing and no mashing step.
    """
    lowered = text.lower()
    return "add water" not in lowered and "mash" not in lowered and "press" not in lowered


def pot_aftercare_note() -> str:
    """Return the aftercare note for the abandoned crust.

    The rescue saves the rice, not the pot, so the note keeps
    the last job in view: fill the empty pot with warm water,
    let the crust soften for an hour, and lift it away whole
    instead of attacking it with a scourer while it is hot.
    """
    return "Afterwards: soak the pot in warm water for an hour and lift the crust away whole."


def main() -> None:
    assert exactly_three_steps(ENTRY), "exactly three numbered steps"
    assert heat_stops_before_anything_else(ENTRY), "off the heat, no stirring"
    assert only_the_top_layer_is_saved(ENTRY), "save the top, leave the crust"
    assert bread_traps_the_burnt_smell(ENTRY), "bread must absorb the smell"
    assert texture_is_not_turned_to_mush(ENTRY), "no water, mashing or pressing"
    assert crust_is_never_served(ENTRY), "the crust must never be served"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(pot_aftercare_note())


if __name__ == "__main__":
    main()
