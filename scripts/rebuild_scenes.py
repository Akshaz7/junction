"""Rebuild scene.glb/scene.json/scene.usdz for non-IFC docs with the current pipeline (P-21 opening infill).
Usage: python scripts/rebuild_scenes.py <list-file|-> [--backup DIR]   (one doc_id per line; '-' = all non-IFC docs with a scene)
Old scene files are copied to DIR/<doc_id>/ first. Run via scripts/heavy.sh, nice."""
import json, shutil, sys, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from pipeline import extrude, usdz

def main():
    src = sys.argv[1]
    bk = Path(sys.argv[sys.argv.index("--backup") + 1]) if "--backup" in sys.argv else REPO.parent / "scene-backup"
    arts = REPO / "artifacts"
    ids = [d.name for d in sorted(arts.glob("*__*")) if (d / "scene.glb").exists() and not (d / "elements.json").exists()] if src == "-" \
        else [l.strip() for l in open(src) if l.strip()]
    ok = fail = 0
    for did in ids:
        art = arts / did
        if not (art / "planmap-1.json").exists() or (art / "elements.json").exists():
            continue
        t = time.time()
        try:
            d = bk / did
            if not d.exists():
                d.mkdir(parents=True)
                for f in ("scene.glb", "scene.json", "scene.usdz"):
                    if (art / f).exists():
                        shutil.copy2(art / f, d / f)
            meta = json.loads((art / "doc.json").read_text()) if (art / "doc.json").exists() else {}
            r = extrude.process(did, art, raster_walls=(meta.get("kind") == "raster"))
            u = usdz.process(did, art) if (d / "scene.usdz").exists() else None
            ok += 1
            print(did, "ok", r.get("glb_kb"), "kb", round(time.time() - t, 1), "s", flush=True)
        except Exception as ex:  # noqa: BLE001
            fail += 1
            print(did, "FAILED", repr(ex)[:200], flush=True)
            for f in ("scene.glb", "scene.json", "scene.usdz"):   # restore backup so a failure never leaves a half scene
                if (d / f).exists():
                    shutil.copy2(d / f, art / f)
    print("done ok", ok, "failed", fail)

main()
