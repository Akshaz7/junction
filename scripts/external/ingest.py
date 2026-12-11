"""Register + ingest the external pilot docs (pages, then raster plan maps) WITHOUT touching artifacts/registry.jsonl.
  .venv/bin/python scripts/external/ingest.py --select      # choose pilot, write results/external/pilot_questions.jsonl
  scripts/heavy.sh .venv/bin/python scripts/external/ingest.py --pages
  scripts/heavy.sh .venv/bin/python vision/build_planmaps.py $(cat results/external/pilot_raster_docs.txt)
"""
import argparse, collections, json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "results/external"
LIC = {"cvcfp": "CC BY-NC 4.0", "pid2graph": "CC BY-SA 4.0", "resplan": "CC BY 4.0"}


def load(name):
    return [json.loads(l) for l in open(OUT / name / "questions.jsonl")]


def select():
    rows = []
    cv = load("cvcfp")
    by = collections.defaultdict(list)
    for r in cv:
        by[r["subset"]].append(r["doc_id"])
    rnd = random.Random(11)
    chosen = set()
    subs = sorted(by)
    docs_by = {s: sorted(set(v)) for s, v in by.items()}
    i = 0
    while len(chosen) < 20:
        s = subs[i % len(subs)]; i += 1
        rnd.shuffle(docs_by[s])
        for d in docs_by[s]:
            if d not in chosen:
                chosen.add(d); break
    rows += [r for r in cv if r["doc_id"] in chosen]
    rows += load("pid2graph") + load("resplan")
    with open(OUT / "pilot_questions.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    docs = sorted({r["doc_id"] for r in rows})
    (OUT / "pilot_docs.txt").write_text("\n".join(docs) + "\n")
    (OUT / "pilot_raster_docs.txt").write_text("\n".join(d for d in docs if not d.startswith("ext_pid2graph")) + "\n")
    print(len(docs), "docs", len(rows), "questions")


def register():
    rows = [json.loads(l) for l in open(OUT / "pilot_questions.jsonl")]
    seen = {}
    for r in rows:
        if r["doc_id"] in seen:
            continue
        ext = Path(r["path"]).suffix.lower().lstrip(".")
        d = {"doc_id": r["doc_id"], "source": r["source"], "formats": [ext], "kind": "raster", "title": Path(r["path"]).stem,
             "pages": 1, "licence": LIC[r["source"][4:]], "credit": r["source"][4:] + " (external stress test, not committed)",
             "heldout": True, "files": {ext: r["path"]}}
        a = ROOT / "artifacts" / r["doc_id"]; a.mkdir(exist_ok=True)
        (a / "doc.json").write_text(json.dumps(d, indent=1))
        seen[r["doc_id"]] = d
    return seen


def pages():
    from pipeline import pages as P
    for did, d in register().items():
        print(P.process((ROOT, ROOT / "artifacts", d)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--select", action="store_true"); ap.add_argument("--pages", action="store_true")
    a = ap.parse_args()
    if a.select: select()
    if a.pages: pages()
