"""Draw the stratified sample of US-desk charts that was read for the style guide.

usage: sample_us.py KEPT_LIST OUT_LIST

Strata are desk (MK, NA, P1) by half-year. 400 charts are allocated in proportion to the strata, at least 4 from
each stratum (or all of it, if smaller), and drawn at random with a fixed seed.
"""

import random
import re
import sys
from collections import defaultdict

desks = ("MK", "NA", "P1")
# KEPT_LIST holds the Asia charts too, and every one of them was read, so they are not sampled.
kept = [l.strip() for l in open(sys.argv[1]) if l.strip()[:2] in desks]
strata = defaultdict(list)
for f in kept:
    y, m = re.search(r"_NS_(\d{4})(\d\d)", f).groups()
    strata[(f[:2], y, int(m) > 6)].append(f)
total, target = len(kept), 400
rng = random.Random(2026)
sample = []
for k in sorted(strata):
    fs = sorted(strata[k])
    n = min(len(fs), max(4, round(target * len(fs) / total)))
    sample += rng.sample(fs, n)
open(sys.argv[2], "w").write("\n".join(sorted(sample)) + "\n")
print(len(sample), "charts from", len(strata), "strata")
