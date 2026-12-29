#!/usr/bin/env python3
"""The second run of six leading systems, 29 December 2026, next to the first run of 24 December.

Published setting (GPT-5.4-mini reader x Gemini 3.5 Flash judge), 1,408 questions, answer key of
2026-12. Leads are paired per page, with a 95% cluster bootstrap over pages (B=10000). Offline;
no API keys. Writes experiments/2026-12-second-run/results.json and prints the table in
RESULTS_2026-12.md. Usage: python second_run_2026_12.py"""
import json, random
from collections import defaultdict
from pathlib import Path
EXP = Path(__file__).resolve().parents[1] / "experiments"
FIRST, SECOND = EXP / "2026-12", EXP / "2026-12-second-run"
NEBULA, NEW = "nebula_prod_2026_12", "gemini4hydrogen_img"
LABELS = {NEBULA: "**Nebula Frontier**", "opus56_img": "Claude Opus 5.6 §", "sonnet56_img": "Claude Sonnet 5.6 §", "gpt61sol_img": "GPT-6.1 Sol",
          "mistral5flash_img": "Mistral 5 Flash", "azure_cu": "Azure Content Understanding", NEW: "Gemini 4 Hydrogen §"}

def load(path):
    """Per page: [points, questions]."""
    pages = defaultdict(lambda: [0.0, 0])
    for l in path.open(encoding="utf-8"):
        r = json.loads(l)
        if r["v3_status"] not in ("kept", "mapping"): continue
        s = r["score_gemini35flash"]
        assert s in (0, 1, 2), (path, r["task_id"])
        pages[r["doc_id"]][0] += s / 2; pages[r["doc_id"]][1] += 1
    assert sum(n for _, n in pages.values()) == 1408 and len(pages) == 99, path
    return pages

def score(run, sample): return 100 * sum(run[d][0] for d in sample) / sum(run[d][1] for d in sample)

one = {n: load(FIRST / "gpt54mini" / f"{n}.jsonl") for n in LABELS if n != NEW}
two = {n: load(SECOND / "gpt54mini" / f"{n}.jsonl") for n in LABELS}
again = {n: load(p) for p in sorted((SECOND / "first_run_pages_scored_again" / "gpt54mini").glob("*.jsonl")) for n in [p.stem]}
both = {n: {d: [(one[n][d][0] + two[n][d][0]) / 2, one[n][d][1]] for d in one[n]} for n in one}
docs = sorted(one[NEBULA])
random.seed(20260705)
samples = [[random.choice(docs) for _ in docs] for _ in range(10000)]

def lead(runs, n):
    v = sorted(score(runs[NEBULA], s) - score(runs[n], s) for s in samples)
    return {"lead": round(score(runs[NEBULA], docs) - score(runs[n], docs), 1), "ci": [round(v[int(q * len(v))], 1) for q in (0.025, 0.975)]}

out = {}
for n in LABELS:
    r = out[n] = {"second_run": round(score(two[n], docs), 1)}
    if n in one: r = out[n] = {"first_run": round(score(one[n], docs), 1), **r, "change": round(score(two[n], docs) - score(one[n], docs), 1)}
    if n in again: r["first_run_pages_scored_again"] = round(score(again[n], docs), 1)
    if n != NEBULA: r["nebula_lead_second_run"] = lead(two, n)
    if n != NEBULA and n in both: r["nebula_lead_both_runs"] = lead(both, n)
(SECOND / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")

gap = lambda r, k: f"{r[k]['lead']:+.1f} [{r[k]['ci'][0]:+.1f}, {r[k]['ci'][1]:+.1f}]" if k in r else "-"
print("| System | First run | Second run | First run's pages, scored again | Nebula Frontier's lead, second run | Nebula Frontier's lead, both runs averaged |")
print("|---|--:|--:|--:|---|---|")
for n, r in out.items():
    print(f"| {LABELS[n]} | {r.get('first_run', '-')} | {r['second_run']} | {r.get('first_run_pages_scored_again', '-')} | {gap(r, 'nebula_lead_second_run')} | {gap(r, 'nebula_lead_both_runs')} |")
