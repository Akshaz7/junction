"""External stress-test question builder (DATASETS). Held-out: never train/tune on these.
Run:  .venv/bin/python scripts/external/build_questions.py
Writes results/external/<name>/questions.jsonl (rows in engine.bench format + how_computed, tolerance).
Data lives in data/external/<name>/ (git-ignored).  doc_id = ext_<name>__<slug(stem)>."""
from __future__ import annotations
import collections, glob, json, pickle, random, re, sys
import xml.etree.ElementTree as ET
from pathlib import Path
from shapely.geometry import Polygon
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
EXT = ROOT / "data/external"
OUT = ROOT / "results/external"
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def row(name, rel, stem, q, ans, typ, unit, how, tol="exact", **kw):
    r = {"path": rel, "doc_id": f"ext_{name}__{slug(stem)}", "source": f"ext_{name}", "question": q, "answer": ans,
         "unit": unit, "type": typ, "how_computed": how, "tolerance": tol}
    r.update(kw)
    return r


def cvcfp(n_pilot=20):
    d = EXT / "cvcfp/ImagesGT"
    rows = []
    imgs = {}
    for f in d.iterdir():
        if f.suffix.lower() in (".png", ".jpg"):
            imgs[f.stem] = f
    for svg in sorted(d.glob("*.svg")):
        stem = re.sub(r"_gt_\d+$", "", svg.stem)
        if stem not in imgs:
            continue
        s = svg.read_text(encoding="utf-8", errors="ignore")
        c = collections.Counter(re.findall(r'<polygon[^>]*class="([^"]+)"', s))
        rel = imgs[stem].relative_to(ROOT).as_posix()
        how = "count of <polygon class=%s> in the CVC-FP ground-truth SVG (de las Heras et al. 2015); one polygon per door swing / window / room"
        for cls, q, key in (("Door", "How many doors are shown on this floor plan?", "doors"),
                            ("Window", "How many windows are shown on this floor plan?", "windows"),
                            ("Room", "How many rooms are shown on this floor plan?", "rooms")):
            rows.append(row("cvcfp", rel, stem, q, c[cls], "count", "count", how % cls,
                            tol="exact" if cls != "Room" else "exact (room-definition ambiguous: annotators mark every enclosed space)",
                            kind=key, subset=re.match(r"^(Ia|Ib|Ic|IIa|IIb|IIc)_|^\d+$", stem).group(0).rstrip("_") if re.match(r"^(Ia|Ib|Ic|IIa|IIb|IIc)_|^\d+$", stem) else "?"))
    return rows


def pid2graph():
    d = EXT / "pid2graph/PID2Graph/Complete/PID2Graph OPEN100"
    ns = {"g": "http://graphml.graphdrawing.org/xmlns"}
    rows = []
    for gf in sorted(d.glob("*.graphml"), key=lambda p: int(p.stem)):
        t = ET.parse(gf).getroot()
        keys = {k.get("id"): k.get("attr.name") for k in t.findall("g:key", ns)}
        c = collections.Counter()
        for n in t.findall(".//g:node", ns):
            lab = {keys[x.get("key")]: x.text for x in n.findall("g:data", ns)}.get("label")
            c[lab] += 1
        rel = (d / f"{gf.stem}.png").relative_to(ROOT).as_posix()
        how = "count of graph nodes with label=%s in the PID2Graph (DLR, CC BY-SA 4.0) OPEN100 ground-truth graphml"
        for lab, q in (("valve", "How many valves are on this piping and instrumentation diagram?"),
                       ("instrumentation", "How many instruments (gauges, transmitters, controllers) are shown on this piping diagram?"),
                       ("pump", "How many pumps are on this piping diagram?"),
                       ("tank", "How many tanks or vessels are on this piping diagram?")):
            if lab in ("pump", "tank") and c[lab] == 0:
                continue
            rows.append(row("pid2graph", rel, f"open100-{gf.stem}", q, c[lab], "count", "count", how % lab,
                            tol="exact (graph-node classes follow PID2Graph taxonomy; valve = all valve symbols)", kind=lab))
    return rows


def resplan(n=8, seed=7):
    base = EXT / "resplan"
    data = pickle.load(open(base / "ResPlan.pkl", "rb"))
    split = json.load(open(base / "split.json"))
    test_ids = set(split["test"]) if isinstance(split, dict) and "test" in split else set()
    pool = [p for p in data if "bedroom" in p and (not test_ids or p["id"] in test_ids) and 2 <= len(getattr(p["bedroom"], "geoms", [p["bedroom"]])) <= 4
            and all(k in p and not p[k].is_empty for k in ("bathroom", "kitchen", "window", "door", "front_door", "wall", "inner"))]
    random.Random(seed).shuffle(pool)
    rend = base / "render"; rend.mkdir(exist_ok=True)
    rows = []
    cols = {"bedroom": (225, 235, 250), "bathroom": (215, 240, 240), "kitchen": (250, 240, 215), "living": (240, 250, 235),
            "balcony": (245, 245, 245)}
    labels = {"bedroom": "BEDROOM", "bathroom": "BATH", "kitchen": "KITCHEN", "living": "LIVING", "balcony": "BALCONY"}
    for p in pool[:n]:
        s = (p["area"] / p["inner"].area) ** 0.5  # m per px (validated: median door width ~1.0 m)
        sc = 4
        W, H = int(260 * sc), int(260 * sc)
        im = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(im)

        def polys(g):
            return [] if g.is_empty else list(getattr(g, "geoms", [g]))

        def draw(g, fill, outline=None):
            for q in polys(g):
                if q.geom_type != "Polygon":
                    continue
                dr.polygon([(x * sc, y * sc) for x, y in q.exterior.coords], fill=fill, outline=outline)
        for k, c in cols.items():
            if k in p:
                draw(p[k], c)
        draw(p["wall"], (30, 30, 30))
        draw(p["window"], (80, 140, 230)); draw(p["door"], (180, 110, 40)); draw(p["front_door"], (180, 110, 40))
        for k, lab in labels.items():
            for q in polys(p.get(k, Polygon())):
                if q.geom_type == "Polygon" and q.area > 600:
                    cx, cy = q.centroid.x * sc, q.centroid.y * sc
                    dr.text((cx - 20, cy), lab, fill=(0, 0, 0))
        stem = f"plan-{p['id']}"
        fp = rend / f"{stem}.png"; im.save(fp)
        rel = fp.relative_to(ROOT).as_posix()
        nd = len(polys(p["door"])) + len(polys(p["front_door"]))
        nw = len(polys(p["window"]))
        nb = len(polys(p["bedroom"])); nba = len(polys(p["bathroom"]))
        sq = s * s
        how = "polygon count in ResPlan pickle (CC BY 4.0, Abouagour & Garyfallidis 2025)"
        rows += [
            row("resplan", rel, stem, "How many doors (including the entrance door) are shown on this floor plan?", nd, "count", "count", how + "; door + front_door"),
            row("resplan", rel, stem, "How many windows are shown on this floor plan?", nw, "count", "count", how + "; window"),
            row("resplan", rel, stem, "How many bedrooms are on this floor plan?", nb, "count", "count", how + "; bedroom"),
            row("resplan", rel, stem, "How many bathrooms are on this floor plan?", nba, "count", "count", how + "; bathroom"),
        ]
        am = lambda g: round(sum(q.area for q in polys(g)) * sq, 2)
        a_bed, a_bath, a_k = am(p["bedroom"]), am(p["bathroom"]), am(p["kitchen"])
        hw = ("polygon area in px^2 x (m/px)^2, m/px=sqrt(plan.area_m2/inner.area_px2); scale validated: median door width over 300 plans = 1.0 m (p10 0.88, p90 1.14)")
        rows += [
            row("resplan", rel, stem, "What is the total area of the bedrooms in square metres?", a_bed, "area", "m2", hw, tol="+-10% (scale derived)"),
            row("resplan", rel, stem, "What is the area of the kitchen in square metres?", a_k, "area", "m2", hw, tol="+-10% (scale derived)"),
            row("resplan", rel, stem, "What is the total area of the bathrooms in square metres?", a_bath, "area", "m2", hw, tol="+-10% (scale derived)"),
        ]
    return rows


if __name__ == "__main__":
    for name, fn in (("cvcfp", cvcfp), ("pid2graph", pid2graph), ("resplan", resplan)):
        rs = fn()
        d = OUT / name; d.mkdir(parents=True, exist_ok=True)
        with open(d / "questions.jsonl", "w") as f:
            for r in rs:
                f.write(json.dumps(r) + "\n")
        print(name, len(rs), "questions", len({r["doc_id"] for r in rs}), "docs")
