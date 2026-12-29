#!/usr/bin/env python3
"""Gemini 4 Hydrogen, GPT-6.1 Terra and GPT-6 Luna as page readers, 28 and 29 December 2026. Both
settings, 1,408 questions, answer key of 2026-12, 95% cluster bootstrap over pages (B=10000). Offline; no API keys. Writes
experiments/2026-12-more-models/results.json and prints the table in RESULTS_2026-12.md.
Usage: python more_models_2026_12.py"""
import json, random
from collections import defaultdict
from pathlib import Path
DIR = Path(__file__).resolve().parents[1] / "experiments" / "2026-12-more-models"
LABELS = {"gemini4hydrogen_img": "Gemini 4 Hydrogen §", "gpt61terra_img": "GPT-6.1 Terra", "gpt6luna_img": "GPT-6 Luna"}
SETTINGS = {"published": ("gpt54mini", "gemini35flash"), "second": ("gemini35flash", "gpt54mini")}

def load(path, judge):
    """Per page: [points, questions] for all scored questions, text & tables, and charts."""
    pages = defaultdict(lambda: {"all": [0.0, 0], "text": [0.0, 0], "charts": [0.0, 0]})
    for l in path.open(encoding="utf-8"):
        r = json.loads(l)
        if r["v3_status"] not in ("kept", "mapping"): continue
        s = r[f"score_{judge}"]
        assert s in (0, 1, 2), (path, r["task_id"])
        for g in ("all", "charts" if r["v3_status"] == "mapping" and r["cell"] == "jp_chart" else "text"):
            pages[r["doc_id"]][g][0] += s / 2; pages[r["doc_id"]][g][1] += 1
    assert sum(p["all"][1] for p in pages.values()) == 1408 and len(pages) == 99, path
    return pages

def score(run, sample, g="all"): return 100 * sum(run[d][g][0] for d in sample) / sum(run[d][g][1] for d in sample)

out = {n: {} for n in LABELS}
for setting, (reader, judge) in SETTINGS.items():
    runs = {n: load(DIR / reader / f"{n}.jsonl", judge) for n in LABELS}
    docs = sorted(runs["gpt61terra_img"])
    assert all(sorted(run) == docs for run in runs.values())
    random.seed(20260705)
    samples = [[random.choice(docs) for _ in docs] for _ in range(10000)]
    for n, run in runs.items():
        v = sorted(score(run, s) for s in samples)
        out[n][setting] = {"overall": round(score(run, docs), 1), "overall_ci": [round(v[int(q * len(v))], 1) for q in (0.025, 0.975)],
                           "text_tables": round(score(run, docs, "text"), 1), "charts": round(score(run, docs, "charts"), 1)}
(DIR / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")

print("| System | Overall [95% CI] | Text & tables | Charts | Second setting [95% CI] |")
print("|---|---|--:|--:|---|")
for n, r in out.items():
    p, s = r["published"], r["second"]
    print(f"| {LABELS[n]} | {p['overall']} [{p['overall_ci'][0]}, {p['overall_ci'][1]}] | {p['text_tables']} | {p['charts']} | "
          f"{s['overall']} [{s['overall_ci'][0]}, {s['overall_ci'][1]}] |")
