"""Wycina piktogramy z arkusza Fonts/led/piktogramy_24.jpg (1 piksel = 1 kropka) do led-picto.js.
Użycie: python tools/build_pictos.py Fonts/led/piktogramy_24.jpg > led-picto.js"""
import sys, json
from PIL import Image
NAMES = [("B", "autobus"), ("M", "metro"), ("K", "kolej / SKM"), ("L", "lotnisko"), ("Z", "zmiana trasy"), ("R", "ramka")]
SKIP_NARROW = 8                       # myślnik obok samolotu (szerokość <= 8) to nie piktogram
im = Image.open(sys.argv[1]).convert("L"); W, H = im.size
on = lambda x, y: im.getpixel((x, y)) > 110
rows = [y for y in range(H) if any(on(x, y) for x in range(W))]; y0, y1 = rows[0], rows[-1]
cols = [any(on(x, y) for y in range(y0, y1 + 1)) for x in range(W)] + [False]
runs, s = [], None
for x, v in enumerate(cols):
    if v and s is None: s = x
    if not v and s is not None: runs.append((s, x - 1)); s = None
runs = [r for r in runs if r[1] - r[0] + 1 > SKIP_NARROW]
assert len(runs) == len(NAMES), runs
out = {}
for (k, _), (a, b) in zip(NAMES, runs):
    out[k] = {"w": b - a + 1, "h": y1 - y0 + 1, "rows": ["".join("#" if on(x, y) else "." for x in range(a, b + 1)) for y in range(y0, y1 + 1)]}
print("var LEDPICTO = " + json.dumps(out, separators=(",", ":")) + ";")
