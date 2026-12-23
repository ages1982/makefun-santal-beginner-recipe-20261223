import os
ENTRY = "Beginner inspired-by Santal 33, 100 g batch: sandalwood 9 g, cedar 4 g, ambrox 3 g, leather accord 2.5 g, papyrus 2 g, iris 2.5 g, violet 1.5 g, cardamom 1.5 g, perfumer's alcohol 74 g. Weigh oils into a clean glass bottle, add alcohol, cap and shake 1 minute. Cure dark and cool 3 weeks, shake daily the first week, then rest 2 days and filter if cloudy. Patch-test a drop inside the elbow; wait 24 h, do not use if red or itchy, avoid eyes/broken skin and flames. Inspired-by, not Le Labo."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (beginner DIY perfume inspired by Santal 33 notes, grams per ingredient for 100 g batch, mixing/maceration, curing, patch-test warning, <=1000 chars); 491 characters, within the 1000-character gate.
