#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete recipe to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

RECIPE = """MISO-PEANUT NOODLES - one 85 g pack, chicken flavour.

BROTH: 1 tbsp miso, 1 tbsp peanut butter, 1 tsp butter, 1 tsp sesame oil, 1 tsp chilli crisp, half a lime.
PROTEIN: 1 egg; 60 g firm tofu, cubed.
VEG: 50 g frozen sweetcorn; 2 spring onions, sliced.
TOPPING: 1 tsp crispy garlic; extra chilli crisp.

1. Boil 500 ml water; egg in 6.5 min, cool, peel, halve.
2. High heat: fry corn 2 min until charred; set aside.
3. Boil noodles 2 min, medium-high; stir in sachet, miso, peanut butter.
4. Add tofu, 1 min. Off heat, stir in butter, sesame oil.
5. Serve: noodles, broth, tofu, corn, egg yolk-up, spring onions, garlic, chilli crisp. Squeeze lime over.

VARIATIONS: (1) Tuna: 60 g drained tinned tuna instead of tofu + pinch of sugar. (2) Tahini: 1 tbsp tahini instead of peanut butter + splash of soy.
TIPS: (1) Cook noodles 30 seconds short; they finish in the broth, stay springy. (2) Butter in off the heat, melts glossy, not split. (3) Eat at once - corn and garlic stay crisp while fresh."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
