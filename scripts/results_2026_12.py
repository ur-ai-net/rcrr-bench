#!/usr/bin/env python3
"""The December 2026 round next to twelve of July's systems, answer key of 2026-12.

Both cross-family settings, on the 1,408 scored questions:
  published = GPT-5.4-mini reader x Gemini 3.5 Flash judge
  second    = Gemini 3.5 Flash reader x GPT-5.4-mini judge
Intervals: 95% cluster bootstrap over pages (B=10000), paired per page for differences.
Offline; no API keys. Usage: python results_2026_12.py [B]
Writes experiments/2026-12/results.json and prints the table in RESULTS_2026-12.md."""
import json, os, random, sys
from pathlib import Path
from collections import defaultdict
ROOT = Path(os.environ.get("PROJECT_ROOT", Path(__file__).resolve().parents[1]))
V3, DEC = ROOT / "experiments" / "v3", ROOT / "experiments" / "2026-12"
B = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
SETTINGS = {"published": ("gpt54mini", "gemini35flash"), "second": ("gemini35flash", "gpt54mini")}
NEBULA = "nebula_prod_2026_12"
JULY = {"fable5_img": "Fable 5", "nebula_staging_tuned_v6": "Nebula Frontier", "gpt56sol_img": "GPT-5.6 Sol",
        "gemini31pro_img": "Gemini 3.1 Pro", "azure_di": "Azure Document Intelligence", "nebula": "Nebula Sovereign",
        "qwen32b_base": "Qwen3-VL-32B (base)", "olmocr": "olmOCR", "mistral_ocr": "Mistral OCR",
        "marker": "Marker", "docling": "Docling", "textract": "AWS Textract"}   # Reducto, LlamaParse: see RESULTS_2026-12.md
GOLD_FAMILY = {"fable5_img", "gemini31pro_img"}

systems = {n: {"label": l, "read": "Jul 2026", "gold_author_family": n in GOLD_FAMILY, "dir": V3}
           for n, l in JULY.items()}
for s in json.loads((DEC / "systems.json").read_text(encoding="utf-8")):
    systems[s["name"]] = {"label": s["label"], "read": "Dec 2026", "gold_author_family": s["gold_author_family"],
                          "dir": DEC}

def load(path, judge):
    """Per page: [points, questions] for all scored questions, text & tables, and charts."""
    pages = defaultdict(lambda: {"all": [0.0, 0], "text": [0.0, 0], "charts": [0.0, 0]})
    n = 0
    for l in path.open(encoding="utf-8"):
        if not l.strip(): continue
        r = json.loads(l)
        if r["v3_status"] not in ("kept", "mapping"): continue
        s = r[f"score_{judge}"]
        assert s in (0, 1, 2), (path, r["task_id"])
        n += 1
        for g in ("all", "charts" if (r["v3_status"] == "mapping" and r["cell"] == "jp_chart") else "text"):
            pages[r["doc_id"]][g][0] += s / 2; pages[r["doc_id"]][g][1] += 1
    assert n == 1408, (path, n)
    return pages

def interval(v):
    v = sorted(v); return [v[int(0.025 * len(v))], v[int(0.975 * len(v))]]

def rounded(ci): return [round(x, 1) for x in ci]

out = {n: {k: s[k] for k in ("label", "read", "gold_author_family")} for n, s in systems.items()}
for setting, (reader, judge) in SETTINGS.items():
    data = {n: load(s["dir"] / reader / f"{n}.jsonl", judge) for n, s in systems.items()}
    docs = sorted(data[NEBULA])
    assert len(docs) == 99 and all(sorted(d) == docs for d in data.values())
    def score(n, sample, g="all"):
        return 100 * sum(data[n][d][g][0] for d in sample) / sum(data[n][d][g][1] for d in sample)
    random.seed(20260705)
    samples = [[random.choice(docs) for _ in docs] for _ in range(B)]
    reps = {n: [score(n, s) for s in samples] for n in systems}
    for n in systems:
        r = {"overall": round(score(n, docs), 1), "overall_ci": rounded(interval(reps[n])),
             "text_tables": round(score(n, docs, "text"), 1), "charts": round(score(n, docs, "charts"), 1)}
        if n != NEBULA:
            r["nebula_minus_system"] = round(score(NEBULA, docs) - score(n, docs), 1)
            ci = interval([a - b for a, b in zip(reps[NEBULA], reps[n])])
            r["nebula_minus_system_ci"] = rounded(ci)
            r["tie"] = ci[0] <= 0 <= ci[1]
        out[n][setting] = r
        out[n][setting + "_exact"] = score(n, docs)

order = sorted(out, key=lambda n: -out[n]["published_exact"])
for n in out:
    for setting in SETTINGS: del out[n][setting + "_exact"]
(DEC / "results.json").write_text(json.dumps({n: out[n] for n in order}, ensure_ascii=False, indent=1) + "\n",
                                  encoding="utf-8")

def gap(r):
    if "tie" not in r: return "-"
    lo, hi = r["nebula_minus_system_ci"]
    return f"{r['nebula_minus_system']:+.1f} [{lo:+.1f}, {hi:+.1f}]{' tie' if r['tie'] else ''}"

print("| # | System | Read | Overall [95% CI] | Text & tables | Charts | Second setting | "
      "Nebula Frontier (Dec) minus system | same, second setting |")
print("|--:|---|---|---|--:|--:|--:|---|---|")
for i, n in enumerate(order, 1):
    p, s = out[n]["published"], out[n]["second"]
    name = out[n]["label"] + (" §" if out[n]["gold_author_family"] else "")
    if n in (NEBULA, "nebula_staging_tuned_v6", "nebula"): name = f"**{name}**"
    print(f"| {i} | {name} | {out[n]['read']} | {p['overall']:.1f} [{p['overall_ci'][0]:.1f}, {p['overall_ci'][1]:.1f}] | "
          f"{p['text_tables']:.1f} | {p['charts']:.1f} | {s['overall']:.1f} | {gap(p)} | {gap(s)} |")
