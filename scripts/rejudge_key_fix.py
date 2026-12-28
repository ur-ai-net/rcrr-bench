#!/usr/bin/env python3
"""Re-judge the questions whose gold answer changed in the 2026-12 answer-key fix
(public_data/key_fix_2026-12.json). Reader answers are kept as they are: the questions
and the Markdown did not change, only the gold. Every stored answer to a changed question
(all systems, both readers) is scored again by both judges with the v3.1 rubric of
rcrr_v3_eval.py. Questions the fix excludes are not judged; their rows get
v3_status "excluded".

Step 1 (API): python rejudge_key_fix.py judge [limit]
   -> experiments/v3/key_fix_2026-12_rejudge.jsonl (resumable)
Step 2 (offline): python rejudge_key_fix.py apply
   -> writes the new scores into experiments/v3/{reader}/{system}.jsonl
Keys: GEMINI_API_KEY, OPENAI_API_KEY (.env)."""
import os, sys, json, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
ROOT = Path(os.environ.get("PROJECT_ROOT", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rcrr_v3_eval as ev

V3 = ROOT / "experiments" / "v3"
FIX = json.loads((ROOT / "public_data" / "key_fix_2026-12.json").read_text(encoding="utf-8"))["changes"]
CHANGED = {c["task_id"]: c for c in FIX if c["change"] != "excluded"}
EXCLUDED = {c["task_id"] for c in FIX if c["change"] == "excluded"}
OUT = V3 / "key_fix_2026-12_rejudge.jsonl"
_lock = threading.Lock()

def todo():
    done = set()
    if OUT.exists():
        for l in OUT.open(encoding="utf-8"):
            if l.strip():
                r = json.loads(l); done.add((r["reader"], r["parser"], r["task_id"]))
    items = []
    for reader in ev.READERS:
        for f in sorted((V3 / reader).glob("*.jsonl")):
            for l in f.open(encoding="utf-8"):
                if not l.strip(): continue
                r = json.loads(l)
                if r["task_id"] in CHANGED and (reader, f.stem, r["task_id"]) not in done:
                    items.append((reader, f.stem, r))
    return items

def judge(limit=None):
    items = todo()
    if limit: items = items[:limit]
    print(f"to judge: {len(items)} answers x {len(ev.JUDGES)} judges", flush=True)
    def work(it):
        reader, parser, r = it
        c = CHANGED[r["task_id"]]
        new = {}
        for j in ev.JUDGES:
            try: new[j] = ev.judge_one(j, r["task_id"], c["question"], c["new_answer"], r["answer"])
            except Exception: new[j] = -1
        rec = {"reader": reader, "parser": parser, "task_id": r["task_id"], "answer": r["answer"],
               **{f"old_score_{j}": r.get(f"score_{j}") for j in ev.JUDGES},
               **{f"new_score_{j}": new[j] for j in ev.JUDGES}}
        with _lock:
            with OUT.open("a", encoding="utf-8") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return rec
    n = 0
    with ThreadPoolExecutor(max_workers=int(os.environ.get("RCRR_WORKERS", "16"))) as ex:
        for _ in as_completed([ex.submit(work, it) for it in items]):
            n += 1
            if n % 200 == 0: print(f"  {n}/{len(items)}", flush=True)
    print("DONE", flush=True)

def apply():
    new = {}
    for l in OUT.open(encoding="utf-8"):
        if l.strip():
            r = json.loads(l); new[(r["reader"], r["parser"], r["task_id"])] = r
    bad = [k for k, r in new.items() if any(r[f"new_score_{j}"] < 0 for j in ev.JUDGES)]
    assert not bad, f"{len(bad)} failed judge calls; re-run judge for them first"
    nchg = nexc = 0
    for reader in ev.READERS:
        for f in sorted((V3 / reader).glob("*.jsonl")):
            rows = [json.loads(l) for l in f.open(encoding="utf-8") if l.strip()]
            for r in rows:
                k = (reader, f.stem, r["task_id"])
                if r["task_id"] in CHANGED:
                    assert k in new, k
                    for j in ev.JUDGES: r[f"score_{j}"] = new[k][f"new_score_{j}"]
                    nchg += 1
                elif r["task_id"] in EXCLUDED:
                    r["v3_status"] = "excluded"; nexc += 1
            f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(f"rows re-scored: {nchg}; rows marked excluded: {nexc}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["judge"]: judge(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    elif sys.argv[1:2] == ["apply"]: apply()
    else: print(__doc__)
