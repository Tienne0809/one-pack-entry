#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry program.

Writes the complete upgraded instant-noodle recipe for one single pack
to /output/entry.txt. Deterministic: same text on every run.
"""
import os

RECIPE = """One-Pack Jammy-Egg Noodle Bowl

1 pack instant noodles with its seasoning packet; 500 ml water; 1 tsp oil; 1 garlic clove; 1 tsp chilli flakes; 60 g sliced chicken; 80 g shredded cabbage; 1 egg; 1 tsp rice vinegar; 1 spring onion; 1 tsp sesame seeds.

1. Boil the egg 6.5 minutes, cool 2 minutes, peel, halve.
2. Heat oil on medium-high 30 seconds; fry garlic and chilli flakes 30 seconds.
3. Stir in the seasoning packet 15 seconds until fragrant.
4. Add 500 ml water, boil on high 2 minutes.
5. Add noodles and chicken; cook 3 minutes on medium.
6. Add cabbage; cook 1 minute more.
7. Turn heat off; stir in rice vinegar.
8. Serve; top with the egg halves, spring onion, sesame seeds.

Variations: Swap chicken for 60 g sliced mushrooms; cook 3 minutes. Swap cabbage for 80 g spinach in step 6.
Tips: Cook noodles 30 seconds less than the packet says so they stay firm. Add vinegar off heat so acid stays bright. Serve at once; noodles soak up broth fast."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
