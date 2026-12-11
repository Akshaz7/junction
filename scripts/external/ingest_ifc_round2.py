"""Register round-2 IFCs as artifacts (doc.json only; never touches artifacts/registry.jsonl) and convert them.
  scripts/heavy.sh .venv/bin/python scripts/external/ingest_ifc_round2.py [--only stem ...]"""
import argparse, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
PILOT = [  # (file stem, licence, credit)  small first
    ("bsi_ifc4_building-architecture", "CC-BY-4.0", "buildingSMART Community sample-test-files / IFC Simple-Scene"),
    ("viktor_SampleBimModelWebinar", "unspecified (stress test only, not redistributed)", "viktor-platform/ifc-sample-models"),
    ("viktor_SampleStructuralModel", "unspecified (stress test only, not redistributed)", "viktor-platform/ifc-sample-models"),
    ("viktor_SampleBuilding", "unspecified (stress test only, not redistributed)", "viktor-platform/ifc-sample-models"),
    ("schep_kanaalplaat", "CC-BY-4.0", "buildingSMART-Community Schependomlaan (BIM Collab Zoom, Dura Vermeer)"),
    ("duplex_a", "CC-BY-ND-3.0 (benchmarking only, no derivatives published)", "Autodesk Revit Duplex via buildingSMART-Community"),
    ("duplex_mep", "CC-BY-ND-3.0 (benchmarking only, no derivatives published)", "Autodesk Revit Duplex via buildingSMART-Community"),
    ("clinic_hvac", "CC-BY-ND-3.0 (benchmarking only, no derivatives published)", "Autodesk Revit Dental Clinic via buildingSMART-Community"),
    ("schependomlaan_design", "CC-BY-4.0", "buildingSMART-Community Schependomlaan design model"),
]
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def did(stem): return f"ext_ifcr2__{slug(stem)}"
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only", nargs="*"); a = ap.parse_args()
    from pipeline import ifc_plans, ifc_scene
    for stem, lic, credit in PILOT:
        if a.only and stem not in a.only: continue
        d = {"doc_id": did(stem), "source": "ext_ifcr2", "formats": ["ifc"], "kind": "ifc", "title": stem, "pages": 1,
             "licence": lic, "credit": credit, "heldout": True, "files": {"ifc": f"data/external/ifc_round2/{stem}.ifc"}}
        art = ROOT / "artifacts" / d["doc_id"]; art.mkdir(exist_ok=True)
        (art / "doc.json").write_text(json.dumps(d, indent=1))
        try:
            if not (art / "elements.json").exists():
                print(d["doc_id"], "scene", ifc_scene.process(ROOT / d["files"]["ifc"], d, art), flush=True)
            if (art / "elements.json").exists():
                print(d["doc_id"], "plans", ifc_plans.process(d["doc_id"], ROOT / "artifacts"), flush=True)
        except Exception as e:  # noqa: BLE001
            print(d["doc_id"], "ERROR", repr(e), flush=True)
