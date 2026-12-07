import os

# Writes the single recipe text the judge reads.

TEXT = """AYAM TANGKAP — Acehnese fried chicken buried in crisp pandan (serves 4)
Chicken: 1kg bone-in pieces; 5 shallots, 4 garlic, 3cm turmeric, 3cm ginger, 1 tsp coriander, 1.5 tsp salt, ground; 500ml coconut water; 2 lemongrass bruised, 3 bay leaves.
Leaves: 6 pandan leaves in 5cm ribbons, 4 sprigs curry leaves, 3 lemongrass sliced thin, 6 shallots sliced, 8 green bird's-eye chilies, 500ml frying oil.
1. Simmer chicken in coconut water with paste, lemongrass, bay, covered, low heat 25-30 min, until just tender and liquid nearly dries; drain, pat dry.
2. Heat oil to 175C. Fry chicken in batches 6-8 min until skin deep gold, crisp at edges; drain.
3. In same oil fry pandan, curry leaves, lemongrass, shallots, chilies 1-2 min until leaves shatter-crisp and shallots bronze; lift out before darkening.
4. Pile chicken on a platter, bury under leaves. Eat with fingers, hunting pieces through the fragrant tangle: crisp skin, turmeric-warm meat, pandan sweetness, curry-leaf perfume.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
