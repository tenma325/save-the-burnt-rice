# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tenma325/save-the-burnt-rice/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tenma325/save-the-burnt-rice/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

This repository holds my entry for the make.fun bounty [Save the Burnt Rice: A Three-Step Kitchen Rescue](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea).

## The rescue in one idea

Exactly three steps, in the order panic demands. First, off the heat and absolutely no stirring, because stirring is how the burnt flavour colonises the whole pot. Second, lift only the loose white top layer in shallow scoops and abandon the bottom centimetre without negotiation. Third, let a thick slice of plain bread sit on the saved rice under a lid for ten minutes and absorb the scorched smell, then fluff gently — no extra water, nothing mashed, so the texture survives.

## And the pot afterwards

The rescue deliberately abandons the crust, but the evening still ends with a pot to wash. The program prints a short aftercare note after the three steps: soak the pot in warm water for an hour and lift the softened crust away whole, instead of scouring it while it is still welded on. Saving dinner should not cost you the saucepan.

## How the rescue is checked

Before writing anything, the program verifies that the entry is exactly three numbered steps, that step one stops the heat and forbids stirring, that step two saves only the top layer and leaves the crust behind, that step three uses the bread trick for the smell, and that no step adds water, pressing or mashing that would turn the rice to mush.

## Running it

```bash
python3 main.py
```

Running the program writes the three steps, followed by a newline, to `/output/entry.txt`, prints the same steps to standard output, and finishes with the pot aftercare note.

## License

MIT — see `LICENSE`.
