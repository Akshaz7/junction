# F-MISTAKES (Claude) — "Mistakes found": checks that catch errors in the customer's own drawings and models

Worktree: /Users/akshatthapa/Workspace/wt/mistakes on branch final/mistakes (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


The founders said their product finds mistakes in customer data. Build engine/mistakes.py: find(doc_ids, root) -> [mistake] per handoff/F-PROJECTS-CONTRACT.md. Only real, checkable findings, each citing the elements involved, with a "check" line telling a person what to look at. Never invent rules.
Checks (general code; skip any whose data is missing):
- Printed room area vs drawn outline (raster/DXF; tolerance: DXF 1%, scans 5% + scale uncertainty; reuse engine/reasoning_parts/checked.py logic).
- Printed room name vs detected room type (reuse checked.py).
- IFC: stored area/volume vs geometry; elements with no storey; duplicate elements (same class, same placement/bbox); doors/windows not hosted in a wall (no IfcRelFillsElement / opening); spaces with no boundary/area; missing key properties on a type where most siblings have it (e.g. 30 of 32 doors have FireRating, 2 do not).
- IFC clashes (simple, fast): pipes/ducts whose bbox passes through a structural beam/column/slab without an opening element; report top N with locations (storey + room if known). Use bboxes from elements.json/piping.json; keep it O(n log n) with a grid.
- Across documents (when 2+ docs of the same building): count/area disagreements per level (the agreements from F-PROJ-ENGINE can call your helper `compare(values)`).
Also: GET /api/docs/{doc_id}/mistakes endpoint (server, small route) and a chat route: "are there any mistakes / errors / problems in this drawing / model?" answers by code from find() with citations, evidence card "Checked".
Tests engine/tests/test_mistakes.py on real artifacts (ac20, clinic plumbing, a few cubicasa scans, a swiss DXF); write results/final/MISTAKES/sample.json with what it finds on 10 real docs; eyeball them: precision first (a false "mistake" in front of the founders is worse than none). Rank by severity, cap at 20 per doc.
Owns: engine/mistakes.py, engine/tests/test_mistakes.py, a small route in server/docs_routes.py (CROSS-FILE), hook in engine/answer.py (CROSS-FILE).

RESULT MISTAKES (Sat 14 Nov, late): PASS
- engine/mistakes.py: find(doc_ids, root), find_doc, compare(values, kind), summary, answer (chat), is_mistakes_question. Cap 20 per doc, worst first, disk+memory cache.
- Checks: IFC stored room area vs outline, stored volume vs box, net>gross area, elements with no storey, exact duplicates (real elements only, not layers/members), openings not in any host, rooms with no/zero area, sibling-missing values (90% of >=10, also Psets when ifcopenshell + source file present), pipe/duct vs beam/column clashes (grid, top 5 + rollup, cross-model with origin offsets and alignment + clash-rate guards), cross-model per-storey room/door/window count mismatch. Plan maps: printed vs drawn area (CAD 1%; scans median-normalised, low severity), dry-room name vs wet fixture.
- Swept 80 real IFC docs + 60 random plan-map docs: no crashes, ~0 to 8 findings each, scans 1 finding in 60. Eyeballed; dropped net>gross volume and layer-type duplicates as false-positive prone. Clinic plumbing+structural+hvac: 12 real-looking pipe/duct-through-beam clashes; ac20 and swiss DXF: 0 (correct); unaligned ac20+clinic: no cross clash.
- Blind file (tested only at end): opening_design__open-source-metal-building-model-open-source-metal-building-exterior-open-source-metal-building-interior -> 3 findings (duplicate furniture, 2 missing-material), no crash.
- Tests: engine/tests/test_mistakes.py 9 pass (answer validated against schema when jsonschema installed). results/final/MISTAKES/sample.json.
- Branch final/mistakes, commit e61c1b4.
- CROSS-FILE: engine/answer.py (hook before complex_q, MISTAKES_OFF env to disable), engine/reasoning.py (attach keeps preset reasoning when res["mistakes"] present), server/docs_routes.py (GET /api/docs/{id}/mistakes).
- NEEDS-AWAIS: none.
- NEEDS: lead to merge; note engine/tests/test_readdraw.py::test_cannot_answer_and_no_image failed once in a combined run (-k answer or reasoning) but passes alone; not investigated.
