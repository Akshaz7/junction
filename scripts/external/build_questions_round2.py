"""Round-2 question files: gold computed by code from the IFC itself (ifcopenshell Qto / property sets / geometry).
Output: results/external/round2/<group>/questions.jsonl + results/external/round2/pilot_questions.jsonl
  .venv/bin/python -I scripts/external/build_questions_round2.py   (run with -I; the IFCs are untrusted data)"""
import collections, json, re, sys
from pathlib import Path
import numpy as np
import ifcopenshell, ifcopenshell.geom, ifcopenshell.util.element as UE, ifcopenshell.util.unit as U
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/external/ifc_round2"
OUT = ROOT / "results/external/round2"
def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
ROWS = collections.defaultdict(list)
def add(group, stem, q, ans, typ, unit, how, tol, kind, **kw):
    r = {"path": f"data/external/ifc_round2/{stem}.ifc", "doc_id": f"ext_ifcr2__{slug(stem)}", "source": "ext_ifcr2",
         "question": q, "answer": round(ans, 3) if isinstance(ans, float) else ans, "unit": unit, "type": typ,
         "how_computed": how, "tolerance": tol, "kind": kind, "subset": group}
    r.update(kw)
    if r["answer"] == 0 or (kind == "slab_area_by_thickness" and "6000 mm" in q) or (kind == "rebar_count_by_size" and "Structural Rebar" in q): return  # degenerate / odd-label rows dropped
    ROWS[group].append(r)
def op(stem): return ifcopenshell.open(str(D / f"{stem}.ifc"))
def sc(m, t="LENGTHUNIT"): return U.calculate_unit_scale(m, t)
def qv(e, names, sets=("Qto_SlabBaseQuantities", "BaseQuantities", "ArchiCADQuantities")):
    ps = UE.get_psets(e)
    for s in sets:
        for n in names:
            if isinstance(ps.get(s, {}).get(n), (int, float)): return ps[s][n]
    return None
def storey_of(e):
    c = UE.get_container(e)
    while c is not None and not c.is_a("IfcBuildingStorey"):
        c = UE.get_aggregate(c) if hasattr(UE, "get_aggregate") else None
    return c
T10, T2 = "+-10%", "+-2%"

# ---------------- slabs ----------------
def slabs():
    stem = "viktor_SampleBimModelWebinar"; m = op(stem); a = sc(m, "AREAUNIT"); L = sc(m)
    S = m.by_type("IfcSlab")
    add("slab", stem, "How many slabs are there in this model?", len(S), "count", "count", "len(IfcSlab)", "exact", "slab_count")
    for d in (300, 200):
        sel = [s for s in S if (qv(s, ["Depth"]) or 0) * L * 1000 > d - 0.5 and (qv(s, ["Depth"]) or 0) * L * 1000 < d + 0.5]
        add("slab", stem, f"What is the total area of the slabs that are {d} mm thick?", sum((qv(s, ["GrossArea"]) or 0) for s in sel) * a, "area", "m2",
            f"sum Qto_SlabBaseQuantities.GrossArea over IfcSlab with Qto Depth = {d} mm (n={len(sel)})", T10, "slab_area_by_thickness")
        add("slab", stem, f"How many slabs are {d} mm thick?", len(sel), "count", "count", f"count IfcSlab with Qto Depth = {d} mm", "exact", "slab_count_by_thickness")
    add("slab", stem, "What is the total volume of all slabs?", sum((qv(s, ["NetVolume"]) or 0) for s in S) * sc(m, "VOLUMEUNIT"), "volume", "m3",
        "sum Qto_SlabBaseQuantities.NetVolume over all IfcSlab", T10, "slab_volume")
    stem = "viktor_SampleStructuralModel"; m = op(stem); a = sc(m, "AREAUNIT"); L = sc(m); S = m.by_type("IfcSlab")
    add("slab", stem, "How many slabs are there in this model?", len(S), "count", "count", "len(IfcSlab)", "exact", "slab_count")
    add("slab", stem, "What is the total area of all slabs?", sum(qv(s, ["GrossArea"]) or 0 for s in S) * a, "area", "m2",
        "sum Qto_SlabBaseQuantities.GrossArea over all IfcSlab", T10, "slab_area")
    ds = collections.Counter(round((qv(s, ["Depth"]) or 0) * L * 1000) for s in S); d = ds.most_common(1)[0][0]
    sel = [s for s in S if round((qv(s, ["Depth"]) or 0) * L * 1000) == d]
    add("slab", stem, f"What is the total area of the slabs that are {d} mm thick?", sum(qv(s, ["GrossArea"]) or 0 for s in sel) * a, "area", "m2",
        f"sum GrossArea over IfcSlab with Qto Depth = {d} mm (n={len(sel)})", T10, "slab_area_by_thickness")
    stem = "viktor_SampleBuilding"; m = op(stem); a = sc(m, "AREAUNIT"); S = m.by_type("IfcSlab")
    add("slab", stem, "How many slabs are there in this building?", len(S), "count", "count", "len(IfcSlab)", "exact", "slab_count")
    add("slab", stem, "What is the total area of all slabs?", sum(qv(s, ["GrossArea"]) or 0 for s in S) * a, "area", "m2",
        "sum Qto_SlabBaseQuantities.GrossArea over all IfcSlab", T10, "slab_area")
    stem = "schep_kanaalplaat"; m = op(stem); a = sc(m, "AREAUNIT"); S = m.by_type("IfcSlab")
    wk = [s for s in S if (UE.get_type(s).Name if UE.get_type(s) else s.ObjectType) == "WK200"]
    add("slab", stem, "How many hollow-core slabs of type WK200 are there?", len(wk), "count", "count", "count IfcSlab whose type/ObjectType name == WK200", "exact", "slab_count_by_type")
    add("slab", stem, "What is the total area of the WK200 hollow-core slabs?", sum(qv(s, ["GrossArea", "NetArea"]) or 0 for s in wk) * a, "area", "m2",
        f"sum BaseQuantities GrossArea (else NetArea) over IfcSlab type WK200 (n={len(wk)})", T10, "slab_area_by_type")
    add("slab", stem, "How many slabs are there in this model?", len(S), "count", "count", "len(IfcSlab)", "exact", "slab_count")
    stem = "schependomlaan_design"; m = op(stem); a = sc(m, "AREAUNIT"); S = m.by_type("IfcSlab")
    tn = lambda s: (UE.get_type(s).Name if UE.get_type(s) else s.ObjectType)
    typ = "IFC_vloer_geisoleerde_kanaalplaat_Rc=3,00 333"; sel = [s for s in S if tn(s) == typ]
    add("slab", stem, "What is the total area of the 333 mm insulated hollow-core floor slabs (IFC_vloer_geisoleerde_kanaalplaat_Rc=3,00)?",
        sum(qv(s, ["GrossArea", "NetArea"]) or 0 for s in sel) * a, "area", "m2", f"sum BaseQuantities GrossArea (else NetArea) over IfcSlab with ObjectType '{typ}' (n={len(sel)})", T10, "slab_area_by_type")
    add("slab", stem, "How many 90 mm floating screed floor slabs (IFC_dekvloer_zwevend) are there?", sum(1 for s in S if tn(s) == "IFC_dekvloer_zwevend 90"), "count", "count",
        "count IfcSlab with ObjectType 'IFC_dekvloer_zwevend 90'", "exact", "slab_count_by_type")
    add("slab", stem, "How many roof slabs (IFC_dakplaat_geisoleerd_Rc=4,00) are there?", sum(1 for s in S if tn(s) == "IFC_dakplaat_geisoleerd_Rc=4,00 206"), "count", "count",
        "count IfcSlab with ObjectType 'IFC_dakplaat_geisoleerd_Rc=4,00 206'", "exact", "slab_count_by_type")

# ---------------- rebar ----------------
def rebar():
    for stem in ("viktor_SampleStructuralModel", "viktor_SampleBimModelWebinar"):
        m = op(stem); L = sc(m); B = m.by_type("IfcReinforcingBar")
        add("rebar", stem, "How many reinforcing bars are in this model?", len(B), "count", "count", "len(IfcReinforcingBar)", "exact", "rebar_count")
        tot = sum(UE.get_psets(b).get("Pset_ReinforcingBarCommon", {}).get("BarLength") or 0 for b in B) * L
        add("rebar", stem, "What is the total length of all reinforcing bars?", tot, "length", "m", "sum Pset_ReinforcingBarCommon.BarLength over all IfcReinforcingBar, x unit scale", T10, "rebar_length")
        refs = collections.Counter(UE.get_psets(b).get("Pset_ElementComponentCommon", {}).get("Reference") for b in B)
        for ref, n in refs.most_common(2):
            if ref:
                add("rebar", stem, f"How many reinforcing bars are of size {ref}?", n, "count", "count", f"count IfcReinforcingBar with Pset_ElementComponentCommon.Reference == {ref}", "exact", "rebar_count_by_size")

# ---------------- baseboard ----------------
def baseboard():
    stem = "duplex_a"; m = op(stem); st = ifcopenshell.geom.settings(); st.set("use-world-coords", True)
    doors = collections.defaultdict(list)
    for r in m.by_type("IfcRelSpaceBoundary"):
        e = r.RelatedBuildingElement
        if e is not None and e.is_a("IfcDoor"): doors[r.RelatingSpace.id()].append(e)
    res = {}
    for s in m.by_type("IfcSpace"):
        if s.Name.startswith("R3") or s.LongName in ("Stair", "Roof"): continue
        sh = ifcopenshell.geom.create_shape(st, s); v = np.array(sh.geometry.verts).reshape(-1, 3); f = np.array(sh.geometry.faces).reshape(-1, 3)
        z0 = v[:, 2].min(); edges = collections.Counter()
        for t in f:
            if all(abs(v[i][2] - z0) < 1e-4 for i in t):
                for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])): edges[tuple(sorted((a, b)))] += 1
        per = sum(float(np.linalg.norm(v[a] - v[b])) for (a, b), c in edges.items() if c == 1) * 1.0
        seen = {d.id(): d for d in doors[s.id()]}
        dw = sum((d.OverallWidth or 0) for d in seen.values()) * sc(m)
        res[s.Name] = (s.LongName, per, dw, len(seen))
    for nm in ("A102", "A103", "A202", "A203", "B102", "B103", "A104"):
        if nm in res:
            ln, per, dw, nd = res[nm]
            add("baseboard", stem, f"How many linear metres of baseboard are needed for room {nm} ({ln}), leaving out the door openings?", per - dw, "length", "m",
                f"perimeter of the IfcSpace floor-face boundary ({per:.3f} m, ifcopenshell geometry) minus OverallWidth of {nd} IfcDoor bounding the space via IfcRelSpaceBoundary ({dw:.3f} m)",
                T10, "baseboard_length")
    tot = sum(per - dw for nm, (ln, per, dw, nd) in res.items() if nm.startswith("A1"))
    add("baseboard", stem, "How many linear metres of baseboard are needed for all the rooms on the ground floor of unit A, leaving out the door openings?", tot, "length", "m",
        "sum over IfcSpace A101..A105 (excl. stair) of floor-face perimeter minus bounding door widths", "+-15%", "baseboard_length_total")

# ---------------- MEP ----------------
def mep():
    stem = "duplex_mep"; m = op(stem); L = sc(m)
    seg = m.by_type("IfcFlowSegment"); cnt = collections.Counter((e.Name or "").split(":")[0] for e in seg)
    add("mep", stem, "How many pipe segments are there?", cnt["Pipe Types"], "count", "count", "count IfcFlowSegment whose Name starts with 'Pipe Types' (Revit pipe family)", "exact", "mep_count")
    ln = sum((UE.get_psets(e).get("PSet_Revit_Dimensions") or {}).get("Length") or 0 for e in seg if (e.Name or "").startswith("Pipe Types")) * L
    add("mep", stem, "What is the total length of pipe?", ln, "length", "m", "sum PSet_Revit_Dimensions.Length of IfcFlowSegment named 'Pipe Types*'", T10, "mep_length")
    add("mep", stem, "How many air terminals, fixtures or other flow terminals are there?", len(m.by_type("IfcFlowTerminal")), "count", "count", "len(IfcFlowTerminal)", "exact", "mep_count")
    add("mep", stem, "How many pipe fittings (elbows, tees, couplings) are there?", len(m.by_type("IfcFlowFitting")), "count", "count", "len(IfcFlowFitting)", "exact", "mep_count")
    add("mep", stem, "How many valves or dampers are there?", len(m.by_type("IfcFlowController")), "count", "count", "len(IfcFlowController)", "exact", "mep_count")
    stem = "clinic_hvac"; m = op(stem); L = sc(m); seg = m.by_type("IfcFlowSegment")
    def ln(prefix):
        return sum(((UE.get_psets(e).get("Dimensions") or {}).get("Length") or 0) for e in seg if (e.Name or "").startswith(prefix)) * L
    for pre, nice in (("Rectangular Duct", "rectangular duct"), ("Round Duct", "round duct"), ("Flex Duct", "flexible duct")):
        n = sum(1 for e in seg if (e.Name or "").startswith(pre))
        add("mep", stem, f"How many {nice} segments are there?", n, "count", "count", f"count IfcFlowSegment whose Name starts with '{pre}'", "exact", "mep_count")
        add("mep", stem, f"What is the total length of {nice}?", ln(pre), "length", "m", f"sum Dimensions.Length of IfcFlowSegment named '{pre}*' x unit scale", T10, "mep_length")
    add("mep", stem, "What is the total length of all ductwork (rectangular, round and flexible)?", ln("Rectangular Duct") + ln("Round Duct") + ln("Flex Duct"), "length", "m",
        "sum of the three duct families", T10, "mep_length")
    add("mep", stem, "How many air terminals and other flow terminals are there?", len(m.by_type("IfcFlowTerminal")), "count", "count", "len(IfcFlowTerminal)", "exact", "mep_count")
    add("mep", stem, "How many dampers and other flow controllers are there?", len(m.by_type("IfcFlowController")), "count", "count", "len(IfcFlowController)", "exact", "mep_count")

# ---------------- multi-storey ----------------
def storeys():
    for stem in ("viktor_SampleBuilding", "viktor_SampleBimModelWebinar", "schependomlaan_design", "duplex_a", "duplex_mep", "clinic_hvac"):
        m = op(stem); st = m.by_type("IfcBuildingStorey"); n = len(st)
        add("storeys", stem, "How many floors (storeys) does the building have?", n, "count", "count", "len(IfcBuildingStorey)", "exact", "storey_count")
        if stem == "viktor_SampleBuilding":
            add("storeys", stem, "How many walls are there in the whole building?", len(m.by_type("IfcWall")), "count", "count", "len(IfcWall)", "exact", "multi_floor_count")
            add("storeys", stem, "How many columns are there in the whole building?", len(m.by_type("IfcColumn")), "count", "count", "len(IfcColumn)", "exact", "multi_floor_count")
            for s in sorted(st, key=lambda x: x.Elevation or 0)[:12:4]:
                k = sum(1 for c in m.by_type("IfcColumn") if UE.get_container(c) == s)
                add("storeys", stem, f"How many columns are on the storey '{s.Name}'?", k, "count", "count", f"count IfcColumn contained (IfcRelContainedInSpatialStructure) in storey {s.Name}", "exact", "per_floor_count")
        if stem == "schependomlaan_design":
            for cls, w in (("IfcDoor", "doors"), ("IfcWindow", "windows"), ("IfcSpace", "rooms")):
                add("storeys", stem, f"How many {w} are there in the whole building?", len(m.by_type(cls)), "count", "count", f"len({cls})", "exact", "multi_floor_count")
            for s in sorted(st, key=lambda x: x.Elevation or 0)[:3]:
                k = sum(1 for c in m.by_type("IfcDoor") if UE.get_container(c) == s)
                add("storeys", stem, f"How many doors are on the storey '{s.Name}'?", k, "count", "count", f"count IfcDoor contained in storey {s.Name}", "exact", "per_floor_count")
        if stem == "duplex_a":
            for cls, w in (("IfcDoor", "doors"), ("IfcWindow", "windows"), ("IfcSpace", "rooms")):
                add("storeys", stem, f"How many {w} are there in the whole building?", len(m.by_type(cls)), "count", "count", f"len({cls})", "exact", "multi_floor_count")
        if stem == "viktor_SampleBimModelWebinar":
            add("storeys", stem, "How many beams are there in the whole building?", len(m.by_type("IfcBeam")), "count", "count", "len(IfcBeam)", "exact", "multi_floor_count")
            add("storeys", stem, "How many columns are there in the whole building?", len(m.by_type("IfcColumn")), "count", "count", "len(IfcColumn)", "exact", "multi_floor_count")

if __name__ == "__main__":
    for fn in (slabs, rebar, baseboard, mep, storeys): fn()
    allr = []
    for g, rs in ROWS.items():
        (OUT / g).mkdir(parents=True, exist_ok=True)
        (OUT / g / "questions.jsonl").write_text("\n".join(json.dumps(r) for r in rs) + "\n"); allr += rs
    (OUT / "pilot_questions.jsonl").write_text("\n".join(json.dumps(r) for r in allr) + "\n")
    print({g: len(r) for g, r in ROWS.items()}, len(allr))
    for r in allr: print(r["subset"], r["kind"], r["doc_id"][9:], "|", r["question"][:70], "->", r["answer"], r["unit"])
