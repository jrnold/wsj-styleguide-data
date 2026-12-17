"""Grey level of the horizontal rules of white-field charts, from rules that fall on a single pixel row.

A rule resampled to the 225-pixel graphic often spreads over two rows, and JPEG ringing then distorts both. A rule
row counts only when the rows above and below it are within 12 levels of white: its level is then the rule's own.
A rule row is one whose level holds, within 12, across at least 35% of the width. The black baseline (under 40) is
left out, and so are colored rows (bar edges) and rows lighter than 200, the pale blue tint of alternate columns.

usage: rule_ink.py IMG_DIR LIST
"""
import statistics, sys
import numpy as np
from PIL import Image

img_dir, list_path = sys.argv[1:3]
levels, rgbs, per_chart = [], [], {}
for f in [l.strip() for l in open(list_path) if l.strip()]:
    rgb = np.asarray(Image.open(f"{img_dir}/{f}").convert("RGB")).astype(int)
    a = rgb.mean(2)
    h, w = a.shape
    white = np.array([np.median(a[y]) >= 235 for y in range(h)])
    found = []
    for y in range(1, h - 1):
        row = a[y]
        lvl = np.median(row[row < 230]) if (row < 230).sum() >= 0.35 * w else None
        if lvl is None or lvl < 40 or lvl > 200 or (np.abs(row - lvl) <= 12).sum() < 0.35 * w:
            continue
        if white[y - 1] and white[y + 1]:
            sel = np.abs(row - lvl) <= 12
            # A neutral rule, not the edge of a colored bar.
            if np.ptp(np.median(rgb[y][sel], 0)) > 12:
                continue
            c = np.median(rgb[y][sel], 0).round().astype(int)
            found.append('#%02x%02x%02x' % tuple(c))
            levels.append(lvl)
            rgbs.append(c)
    per_chart[f] = found
for f, v in per_chart.items():
    print(f, v)
q = statistics.quantiles(levels, n=4)
m = np.median(np.array(rgbs), 0).round().astype(int)
print(f"{len(levels)} rules on {sum(1 for v in per_chart.values() if v)} charts: median level {statistics.median(levels)},"
      f" quartiles {q}, median colour #{m[0]:02x}{m[1]:02x}{m[2]:02x}")
