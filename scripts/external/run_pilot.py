"""Run engine.answer over results/external/pilot_questions.jsonl; custom tolerance (area +-10% for scale-derived rows).
  scripts/heavy.sh .venv/bin/python scripts/external/run_pilot.py [--fake] [--max-usd 3] [--tag live]"""
import argparse, collections, json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
ap = argparse.ArgumentParser(); ap.add_argument("--fake", action="store_true"); ap.add_argument("--max-usd", type=float, default=3.0)
ap.add_argument("--tag", default="live"); ap.add_argument("--dir", default="results/external"); ap.add_argument("--limit", type=int)
a = ap.parse_args()
if a.fake: os.environ["MODELS_FAKE"] = "1"
from engine import bench
rows = [json.loads(l) for l in open(ROOT / a.dir / "pilot_questions.jsonl")][: a.limit]
res = bench.run(rows, concurrency=2, max_usd=a.max_usd)
meta = {(r["doc_id"], r["question"]): r for r in rows}
out = []
for r in res["results"]:
    m = meta[(r["doc_id"], r["question"])]
    g, v = m["answer"], r["value"]
    if r["outcome"] in ("abstained", "error"): o = r["outcome"]
    else:
        try: v = float(v)
        except Exception: v = None
        if v is None: o = "abstained"
        elif m["type"] == "count": o = "correct" if round(v) == round(g) else "wrong"
        else:
            tl = 0.15 if m.get("tolerance") == "+-15%" else 0.10
            o = "correct" if abs(v - g) <= max(0.05, tl * abs(g)) else "wrong"
    r.update(outcome=o, kind=m.get("kind", m["type"]), subset=m.get("subset"), gold=g, value=v if v is not None else r["value"])
    out.append(r)
with open(ROOT / a.dir / f"pilot.{a.tag}.rows.jsonl", "w") as f:
    for r in out: f.write(json.dumps(r) + "\n")
def cell(keyf):
    c = collections.defaultdict(collections.Counter)
    for r in out: c[keyf(r)][r["outcome"]] += 1; c[keyf(r)]["n"] += 1
    return {k: dict(v, acc=round(v["correct"] / v["n"], 3)) for k, v in sorted(c.items())}
summ = {"by_dataset_kind": cell(lambda r: f"{r['source']} x {r['kind']}"), "by_dataset": cell(lambda r: r["source"]),
        "by_type": cell(lambda r: r["type"]), "usd": round(sum(r["cost_usd"] for r in out), 4), "n": len(out)}
(ROOT / a.dir / f"pilot.{a.tag}.summary.json").write_text(json.dumps(summ, indent=1))
print(json.dumps(summ, indent=1))
