#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

Deterministic: writes the recipe to /output/entry.txt (and prints it).
"""

import os

RECIPE = (
    "FRIDGE RAID POWER BREAKFAST (10 min, ~25g protein): scramble 2 eggs in a hot oiled pan, "
    "toss in last night's leftover rice and a handful of spinach, splash soy sauce, stir 2 minutes. "
    "Top with chilli flakes and spring onion. One pan, zero skill, no washing-up lecture — "
    "student fuel that actually keeps you full until lunch."
)


def main():
    # Guard: the bounty requires a single recipe of 1-1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"entry length {len(RECIPE)} out of range"
    assert RECIPE.count("\n") == 0, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
