# F-MEP (Claude) — building services and structure in IFC models, answered exactly by code

Worktree: /Users/akshatthapa/Workspace/wt/mep on branch final/mep (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


Problem (tested tonight on ifc_models__bsc-clinic-clinic-plumbing):
- "What is the total length of piping?" works (Verified 97%, $0.004) BUT lists sizes as "DN1 / DN0": dn_mm in artifacts/*/piping.json is in FEET for Revit imperial models (0.131 ft = 40 mm, 0.0492 = 15 mm, 0.328 = 100 mm; 833 segments carry exactly 1.0 which is likely a default/unset value). vision/piping.py already has a unit guard (commit fed3641) but the clinic artifact predates it; re-extracting produced "DN304" for the 1.0 values — also wrong. Also check ifc_models__bsc-duplex-duplex-plumbing-20121113 (mixed 0.082 and 25.0).
- "How many MEP components are there by system type?" fell to the AI reader (14 s, $0.04, Estimate 57%) and wrongly said "the model gives no breakdown by system type" — piping.json has 8 systems (Sanitary, Domestic Hot/Cold Water, Storm, Hydronic Supply/Return...).
- "What types of pipes are used?" → reader, Estimate 58%, "only Waste could be listed" — the data has 6 pipe types (Hot Water 871, Waste 822, Cold Water 822, Vent 250, Storm 80, Mechanical 48).
- Answers leaked jargon ("IfcFlowController").

Do:
1. Fix diameter units robustly (general rule: use IfcUnit + cross-section of the geometry; values that match no plausible unit or are constant placeholders → "size not recorded", never a fake DN). Nominal sizes: snap to standard DN series where within 10%. Re-extract piping.json for ALL plumbing/MEP IFCs in artifacts (list them: ifc_models__*plumbing*, ifc_bench__*plumbing*, *mep*, *hvac*, *electrical*). Write results/final/MEP/units_before_after.json.
2. A general MEP + structure index answered by code (new module engine/mep.py, one hook in engine/analytics.py or engine/answer.py): for ANY IFC, group distribution elements (IfcFlowSegment/Fitting/Terminal/Controller/MovingDevice/StorageDevice/Treatment, IfcPipe*/IfcDuct*/IfcCableCarrier*/IfcLightFixture/IfcOutlet/IfcFireSuppressionTerminal/IfcSanitaryTerminal/IfcAlarm/IfcSensor etc., IFC2x3 and IFC4) and structure (IfcColumn, IfcBeam, IfcSlab, IfcFooting, IfcPile, IfcWall structural, IfcMember, IfcReinforcingBar) by system, type, storey, size, material. Answer: counts, lengths (pipes, ducts, cable trays), volumes/areas (concrete from Qto/psets or geometry), "which systems", "which types", "how many X on level N", "how many sprinklers / lights / sockets / valves", "total duct length by system", "concrete volume of slabs on level 1". Plain-English names: map IFC classes and Revit type strings to words ("Pipe Types:Hot Water:699832" → "hot water pipe"; IfcFlowController → "valves and controls"). Citations carry item_ids so the 3D view glows them; evidence card shows Found/Measured/Checked (e.g. "Checked: sum of segment lengths equals the model's own system total" when a Qto total exists).
3. Route these questions to code BEFORE the reader (general regexes + checking the IFC actually has such elements; if it has none say so plainly: "This model has no electrical elements").
4. Tests in engine/tests/test_mep.py on real artifacts (clinic plumbing, duplex plumbing, ac20, any IFC with ducts/electrical you find). The 6 piping questions in data/junction-dataset-preview/questions.jsonl and every MEP/structure question in sample200 / the full question set: report before/after correctness.
Owns: engine/mep.py (new), vision/piping.py, the pipe section of engine/analytics.py (lines ~920–1060), engine/tests/test_mep.py, artifacts/*/piping.json and artifacts/*/mep.json (you may write these).

RESULT F-MEP (23:09): PASS
- Pipe sizes are now unit-safe (standard DN snap, "size not recorded" for placeholders): clinic plumbing sizes DN10..DN100, duplex plumbing DN6..DN50; no DN0/DN304. All MEP piping.json re-extracted (results/final/MEP/units_before_after.json).
- engine/mep.py answers systems, types, counts, lengths, sizes and structure (columns, beams, slabs, concrete volume, by level) by code with item_ids; hooked once in engine/analytics.py after quantity_takeoff. Clinic "by system type" and "types of pipes" now code (were reader, Estimate 57-58%). Models with no services say so plainly.
- engine/tests/test_mep.py: 9 pass. Full engine/tests: same 20 pre-existing failures as before, none new (3 older tests updated for new wording: test_quantity_takeoff, test_textqa).
- Question before/after (67 unique MEP/structure preview questions on IFC): answered by code 5 -> 34; mean numeric overlap with reference 0.36 when code answers (many references describe the full MEP model while the uploaded file is architectural, where we honestly say no services).
- Unseen file: ifc_models__resbim-110-model, tested only at the end: no-services, no-columns and concrete-slab questions answered honestly, no crash.
- branch final/mep, last commit 5018513
- CROSS-FILE: engine/analytics.py (4-line hook), engine/reasoning.py (10 lines), vision/piping.py (owned), scripts/mep_*.py (new), 3 tests (test_quantity_takeoff, test_textqa edits)
- NEEDS-AWAIS: none
- NEEDS: integrator merge final/mep; re-run vision/piping extraction on new uploads happens automatically via mep.load_index
