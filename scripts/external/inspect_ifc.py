import sys, glob, collections, ifcopenshell
for f in sorted(glob.glob(sys.argv[1])):
    try: m = ifcopenshell.open(f)
    except Exception as e: print(f, "ERR", e); continue
    c = collections.Counter(e.is_a() for e in m.by_type("IfcProduct"))
    keys = ["IfcBuildingStorey","IfcWall","IfcWallStandardCase","IfcSlab","IfcDoor","IfcWindow","IfcSpace","IfcPipeSegment","IfcDuctSegment","IfcFlowSegment","IfcCableCarrierSegment","IfcReinforcingBar","IfcReinforcingMesh","IfcBeam","IfcColumn","IfcAirTerminal","IfcFlowTerminal","IfcSanitaryTerminal","IfcValve","IfcLightFixture","IfcFlowFitting"]
    q = collections.Counter()
    for r in m.by_type("IfcElementQuantity"): q[r.Name]+=1
    print(f.split('/')[-1], m.schema, {k:c[k] for k in keys if c[k]}, "Qto:", dict(q.most_common(6)), "systems", len(m.by_type("IfcSystem")))
