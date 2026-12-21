import os

RECIPE = """Good Girl, Inspired - Kitchen Perfumery (30 g, ~17%)
Public notes only: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla.
Weigh (0.01 g scale) into a clean glass bottle:
- Perfumer's alcohol 190-proof: 24.85 g
- Vanilla absolue: 1.00 g (sweet base anchor)
- Tuberose absolute 10%: 1.20 g (floral heart, highest)
- Jasmine sambac absolute 10%: 0.90 g
- Tonka bean absolute 10%: 0.80 g
- Coffee CO2 extract: 0.60 g (dark middle, under the florals)
- Cacao absolute: 0.50 g
- Bitter almond oil: 0.15 g (potent - never exceed)

Mix: alcohol first, then vanilla, tonka, cacao; swirl until fully dissolved. Add tuberose, jasmine, coffee; almond last. Cap, shake 30 s.
Macerate: cool dark cupboard 4 weeks, shake gently every 2-3 days; coffee softens, florals bloom by week 3. Cure 1 extra week after any tweak, then decant to spray bottle.
Safety: patch-test inside elbow, wait 24 h; stop if redness/itching. Avoid broken skin, eyes, flames; not for children. Label date + ingredients."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(len(RECIPE))
