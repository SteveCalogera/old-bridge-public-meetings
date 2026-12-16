"""Split speaker numbers that mix several voices into separate speakers.

    .venv/bin/python -I scripts/resplit.py "meetings/<title>" 5 41

The automatic grouping sometimes puts several people under one number (common on 2020-2021
Zoom recordings). This regroups only the given numbers by voice, with a stricter threshold.
The biggest new group keeps the old number; the others get new numbers. All of them get an
empty name in names.json, then voice memory names the ones it knows and the transcript and
speakers-to-name.md are rebuilt. Fill in the blanks and run ./transcribe.sh --rename as usual.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage

THRESHOLD = 0.45   # cosine distance; the normal grouping uses 0.70
MIN_SEC = 15       # a voice needs this much speech to become its own speaker


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    m = Path(sys.argv[1])
    targets = [int(a) for a in sys.argv[2:]]
    w = m / "work"
    segs = json.loads((w / "speakers.json").read_text(encoding="utf-8"))
    data = np.load(w / "emb.npz")
    norms = np.linalg.norm(data["emb"], axis=1, keepdims=True)
    emb = data["emb"] / np.where(norms == 0, 1, norms)
    valid = data["valid"]
    names = json.loads((m / "names.json").read_text(encoding="utf-8"))
    nxt = max(s["speaker"] for s in segs) + 1

    for t in targets:
        idx = [i for i, s in enumerate(segs) if s["speaker"] == t]
        v = [i for i in idx if valid[i]]
        if len(v) < 3:
            print(f"speaker {t}: too little speech to split")
            continue
        lab = fcluster(linkage(emb[v], "average", "cosine"), THRESHOLD, "distance")
        dur = {}
        for i, g in zip(v, lab):
            dur[g] = dur.get(g, 0) + segs[i]["end"] - segs[i]["start"]
        big = sorted([g for g in dur if dur[g] >= MIN_SEC], key=lambda g: -dur[g]) or [max(dur, key=dur.get)]
        cents = {}
        for g in big:
            c = emb[[i for i, x in zip(v, lab) if x == g]].mean(0)
            cents[g] = c / np.linalg.norm(c)
        ids = {g: (t if k == 0 else nxt + k - 1) for k, g in enumerate(big)}
        nxt += len(big) - 1
        for i, g in zip(v, lab):
            if g not in ids:
                g = max(big, key=lambda b: float(emb[i] @ cents[b]))
            segs[i]["speaker"] = ids[g]
        mids = np.array([(segs[i]["start"] + segs[i]["end"]) / 2 for i in v])
        for i in idx:
            if not valid[i]:
                j = v[int(np.argmin(np.abs(mids - (segs[i]["start"] + segs[i]["end"]) / 2)))]
                segs[i]["speaker"] = segs[j]["speaker"]
        for k in ids.values():
            names[str(k)] = ""
        print(f"speaker {t}: {len(big)} voices -> numbers {sorted(ids.values())}")

    (w / "speakers.json").write_text(json.dumps(segs), encoding="utf-8")
    (m / "names.json").write_text(json.dumps(names, indent=1, ensure_ascii=False), encoding="utf-8")
    py = [sys.executable, "-I", str(Path(__file__).with_name("meeting.py"))]
    subprocess.run(py + ["name", str(m)], check=True)
    subprocess.run(py + ["render", str(m)], check=True)


if __name__ == "__main__":
    main()
