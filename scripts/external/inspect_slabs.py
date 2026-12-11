import sys, collections, ifcopenshell, ifcopenshell.util.element as UE
for f in sys.argv[1:]:
    m = ifcopenshell.open(f); n=0; types=collections.Counter(); has=collections.Counter()
    for s in m.by_type("IfcSlab"):
        ps = UE.get_psets(s)
        qs = {k:v for k,v in ps.items() if 'uant' in k}
        w = None
        for k,v in qs.items():
            for key in ("Width","Depth","Thickness","NetThickness"):
                if key in v: w=(k,key,v[key])
        mat = UE.get_material(s)
        th = None
        if mat is not None and mat.is_a("IfcMaterialLayerSetUsage"): mat = mat.ForLayerSet
        if mat is not None and mat.is_a("IfcMaterialLayerSet"): th = round(sum(l.LayerThickness for l in mat.MaterialLayers),4)
        has["qto_w" if w else "no_qto_w"]+=1; has["layer" if th else "nolayer"]+=1
        types[(s.PredefinedType if hasattr(s,'PredefinedType') else None, UE.get_type(s).Name if UE.get_type(s) else s.ObjectType)]+=1
        if n<2: print("  ", s.Name, w, th, list(qs)[:3]); n+=1
    print(f.split('/')[-1], dict(has), types.most_common(5))
