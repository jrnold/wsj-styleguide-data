"""Download the chart images listed in manifest.tsv from the Internet Archive and check their SHA-256.

usage: python3 fetch_images.py OUT_DIR

Each image is fetched in the Wayback Machine's raw form (`im_`), at the capture named in the manifest, so it is
byte-for-byte the file that was measured. Images already in OUT_DIR with the right hash are skipped, so a rerun
retries only the failures. The images belong to Dow Jones & Company and are not in this repository.
"""

import csv
import hashlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

here = Path(__file__).parent
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(open(here / "manifest.tsv"), delimiter="\t"))
UA = {"User-Agent": "wsj-styleguide-data/1.0 (research)"}


def ok(path, sha):
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == sha


def fetch(r):
    path = out / r["file"]
    if ok(path, r["sha256"]):
        return r["file"], "kept"
    url = f"https://web.archive.org/web/{r['timestamp']}im_/{r['original']}"
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as resp:
                data = resp.read()
            if hashlib.sha256(data).hexdigest() == r["sha256"]:
                path.write_bytes(data)
                return r["file"], "fetched"
            return r["file"], "hash mismatch"
        except Exception:
            time.sleep(2 * (i + 1))
    return r["file"], "failed"


with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(fetch, rows))
failed = [f"{f}: {s}" for f, s in results if s not in ("kept", "fetched")]
print(len(rows) - len(failed), "of", len(rows), "images in", out)
if failed:
    print("\n".join(failed), file=sys.stderr)
    sys.exit(1)
