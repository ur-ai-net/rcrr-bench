#!/usr/bin/env python3
"""Headline numbers of the README / technical report, from experiments/v3.

Published setting: GPT-5.4-mini reader x Gemini 3.5 Flash judge, the scored questions
(v3_status "kept" + the human-reviewed "mapping" questions).
  Overall        = all scored questions
  Text & tables  = all scored questions except the mapping questions on chart pages
  Charts         = the mapping questions on chart pages
CIs: cluster bootstrap over pages (B=10000), paired per-page differences for comparisons.
Offline; no API keys. Usage: python headline_v3.py [B]"""
import os, sys, json, random
from pathlib import Path
from collections import defaultdict
ROOT = Path(os.environ.get("PROJECT_ROOT", Path(__file__).resolve().parents[1]))
V3 = ROOT / "experiments" / "v3"
B = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
READER, JUDGE = "gpt54mini", "gemini35flash"
PRIMARY = ["fable5_img", "nebula_staging_tuned_v6", "gpt56sol_img", "gemini31pro_img", "azure_di", "nebula",
           "reducto", "qwen32b_base", "olmocr", "mistral_ocr", "marker", "docling", "llamaparse", "textract"]
PAIRS = [("nebula_staging_tuned_v6", "fable5_img"), ("nebula_staging_tuned_v6", "gpt56sol_img"),
         ("nebula_staging_tuned_v6", "gemini31pro_img"), ("nebula_staging_tuned_v6", "azure_di"),
         ("nebula", "azure_di"), ("nebula", "qwen32b_base")]
random.seed(20260705)

def group(r):
    return "charts" if (r["v3_status"] == "mapping" and r["cell"] == "jp_chart") else "text"

agg, nq = {}, {}
for f in sorted((V3 / READER).glob("*.jsonl")):
    d = defaultdict(lambda: defaultdict(lambda: [0.0, 0]))
    n = 0
    for l in f.open(encoding="utf-8"):
        if not l.strip(): continue
        r = json.loads(l)
        if r["v3_status"] not in ("kept", "mapping"): continue
        s = r.get(f"score_{JUDGE}", -1)
        if s < 0: continue
        n += 1
        for g in ("all", group(r)):
            d[r["doc_id"]][g][0] += s / 2; d[r["doc_id"]][g][1] += 1
    agg[f.stem], nq[f.stem] = d, n
systems = sorted(agg)
docs = sorted(set.intersection(*(set(agg[p]) for p in systems)))

def score(p, sample, g="all"):
    num = sum(agg[p][d][g][0] for d in sample); den = sum(agg[p][d][g][1] for d in sample)
    return 100 * num / den if den else float("nan")

reps = {p: {g: [] for g in ("all", "text")} for p in systems}
for _ in range(B):
    s = [random.choice(docs) for _ in docs]
    for p in systems:
        for g in reps[p]: reps[p][g].append(score(p, s, g))
def ci(v):
    v = sorted(v); return v[int(0.025 * len(v))], v[int(0.975 * len(v))]

out = {"setting": f"{READER} reader x {JUDGE} judge", "pages": len(docs),
       "questions": {p: nq[p] for p in systems}, "systems": {}, "paired": {}}
for p in systems:
    lo, hi = ci(reps[p]["all"])
    out["systems"][p] = {"overall": round(score(p, docs), 1), "text_tables": round(score(p, docs, "text"), 1),
                         "charts": round(score(p, docs, "charts"), 1), "overall_ci": [round(lo, 1), round(hi, 1)]}
for a, b in PAIRS:
    for g in ("all", "text"):
        diffs = [x - y for x, y in zip(reps[a][g], reps[b][g])]
        lo, hi = ci(diffs)
        out["paired"][f"{a} - {b} ({g})"] = [round(score(a, docs, g) - score(b, docs, g), 1), round(lo, 1), round(hi, 1)]
print(f"pages={len(docs)} questions={sorted(set(nq.values()))} B={B}")
print(f"{'system':26} {'overall':>8} {'text&tab':>9} {'charts':>7}   95% CI")
for p in sorted(systems, key=lambda x: -out["systems"][x]["overall"]):
    v = out["systems"][p]; mark = "*" if p in PRIMARY else " "
    print(f"{mark}{p:25} {v['overall']:8.1f} {v['text_tables']:9.1f} {v['charts']:7.1f}   [{v['overall_ci'][0]:.1f}, {v['overall_ci'][1]:.1f}]")
for k, (d, lo, hi) in out["paired"].items():
    print(f"  {k:52} {d:+5.1f} [{lo:+.1f}, {hi:+.1f}]")
json.dump(out, open(V3 / "headline.json", "w"), indent=1)
