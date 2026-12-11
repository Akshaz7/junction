# F-MUNICHQ (IFC judge questions; urgent). Read FINAL-COMMON.md first.
On the judges' 33.5 MB IFC (data: city_house_munich_arc; Revit IFC4X3), 3 of the 9 judge questions answer badly on prod (main 7f215e4):
Q1 "What is this drawing?" fails ("could not tell which elements"). An IFC needs a general overview answer: project/building name, authoring app, schema, storeys (deduped), element counts by main class, total room area, and units, all cited from the index. Make this work for ANY IFC.
Q5 "How many linear metres of baseboard do I need?" gives "Quantity unavailable": 19 rooms lack footprint/space boundaries. Derive each room's perimeter from the IfcSpace geometry (the same footprint the measured-area path uses; see pipeline/ifc_quantities.py footprint_perimeter, engine/analytics baseboard) when space boundaries are missing; subtract door widths at the room boundary; mark the result Estimate when derived. Per room + total.
Q8 "total length of pipes or ducts" gives "0.00 m of service elements" on an architectural model with no MEP. It must say plainly "This model has no pipe or duct elements (architectural model)", with value null/abstained, never a 0.00 m answer that looks measured.
Also check Q9 "fire rating of the doors in the third basement": if the model has no third basement, say which basements/levels exist.
Test on Munich + 2 other IFCs from different tools + 1 blind. MODELS_FAKE sample200: 0 correct-to-wrong. Commit "F-MUNICHQ: ..."; append RESULT with the before/after answer text for each question. Target 35 min.

RESULT F-MUNICHQ (2026-11-15T03:42:23+02:00): PASS
- Fixed Q1/Q5/Q8/Q9 by general IFC/index/geometry code; no live models or spend. Q5: 19 rooms, 244.7830 m of true floor outlines minus 23.1700 m of doorway widths = 221.6130 m, labelled Estimate, complete calculation record and per-room table.
- Validation: 167 targeted tests passed; sample200 149 correct / 31 wrong / 7 abstained / 13 unscored before AND after, 0 correct-to-wrong. 45/45 native-source/blind checks passed. Sources: Munich Revit IFC4X3, AC20 ArchiCAD IFC4, buildingSMART SketchUp IFC4; extra Schependomlaan ArchiCAD IFC2X3 exercised. Blind chosen before implementation and opened only at final validation: data/full/junction-dataset/data/ifc_models/resbim-92_model.ifc (Revit 2026 IFC4); missing rooms correctly abstained.
- branch: final/munichq; commit: 1987854c3357862677aeaf217a8cd8636f437226
- CROSS-FILE: engine/honesty.py, engine/numeric.py, engine/props.py, engine/solvers/data.py, engine/solvers/solve.py, pipeline/ifc_quantities.py, engine/tests/test_ifc_quantities.py (small shared route/metadata/quantity hooks and updated regression expectation).
- NEEDS-AWAIS: none.
- NEEDS: merge and deploy backend; publish results/final/MUNICHQ/munich-ifc-quantities.json to ifc_bench__city-house-munich-arc/ifc-quantities.json through the existing artifact-store top-up path if production lacks the original source IFC. Offline sidecar test passes (19 rooms, 221.613 m, Estimate, complete calc); new IFC ingestion writes this geometry automatically.
- Known baseline: 14 unrelated engine/tests/test_numeric_values.py area/filter failures reproduced with the original HEAD numeric code; left outside this row. The targeted IFC/router/property/honesty suite passes.
- Full evidence and reproducible commands: results/final/MUNICHQ/report.json, questions.before.json, questions.after.json, real-files.json, offline-sidecar.json.

Before/after Munich answer text (exact local MODELS_FAKE=1 responses):

Q1: What is this drawing?
BEFORE:
**I could not tell which elements the question is about, so I would rather not guess.**
AFTER:
**This is an IFC building model: Neubau Reihenhaus mit Keller.** [1]

- Project: 0001; Autodesk Revit 2025 (ENU); IFC4X3; indexed units: m. [1]
- 5 distinct levels: 0. Foundation (-3.24 m); 1. Kellergeschoss (-2.82 m); 2. Erdgeschoss (-0 m); 3. Obergeschoss (2.89 m); 4. Dachgeschoss (5.71 m). [2]
- Indexed elements: 83 walls, 19 slabs, 19 rooms, 16 doors, 13 windows, 6 stairs, 3 roofs, 55 other building elements. [3]
- 170.30 m² room floor area (measured from indexed room geometry where quantities are missing). Room areas are not gross building area. [4]

Q5: How many linear metres of baseboard do I need?
BEFORE:
**Quantity unavailable.**

- 19 rooms lack a footprint, space boundaries, or a boundary door width.
AFTER:
**Estimated baseboard: 221.61 linear metres.** [1][2][3][4]

- Room floor outlines minus door widths; each room side is counted separately.
- Estimate: door adjacency is derived from room and door geometry because space boundaries are missing. Check openings before ordering.

| Room | Level | Outline (m) | Door openings (m) | Baseboard (m) |
|---|---|---:|---:|---:|
| 1 Technik/HK [1] | 1. Kellergeschoss | 14.05 | 0.98 | 13.07 |
| 2 Keller/HK [1] | 1. Kellergeschoss | 11.44 | 0.98 | 10.46 |
| 3 Vorraum/HK [1] | 1. Kellergeschoss | 12.49 | 3.92 | 8.57 |
| 4 Gäste WC/HK [1] | 1. Kellergeschoss | 7.73 | 0.98 | 6.75 |
| 5 Keller/HK [1] | 1. Kellergeschoss | 14.44 | 0.98 | 13.46 |
| 7 Diele/FBH [2] | 2. Erdgeschoss | 7.67 | 2.41 | 5.26 |
| 8 Wohnen/Essen/FBH [2] | 2. Erdgeschoss | 30.21 | 1.86 | 28.35 |
| 9 z.KG/FBH [2] | 2. Erdgeschoss | 4.15 | 0.88 | 3.27 |
| 11 Kind/FBH [3] | 3. Obergeschoss | 15.96 | 0.98 | 14.98 |
| 12 Flur/FBH [3] | 3. Obergeschoss | 17.89 | 2.94 | 14.95 |
| 13 Bad/FBH [3] | 3. Obergeschoss | 11.49 | 0.98 | 10.51 |
| 15 Kind/FBH [3] | 3. Obergeschoss | 14.12 | 0.98 | 13.14 |
| 16 Ankleide/FBH [4] | 4. Dachgeschoss | 16.63 | 0.98 | 15.65 |
| 18 Schlafen/FBH [4] | 4. Dachgeschoss | 21.89 | 1.66 | 20.23 |
| 17 Bad/FBH [4] | 4. Dachgeschoss | 6.90 | 0.68 | 6.22 |
| 19 Luftraum [4] | 4. Dachgeschoss | 10.05 | 0.00 | 10.05 |
| 14 Luftraum [3] | 3. Obergeschoss | 9.47 | 0.00 | 9.47 |
| 10 Luftraum [2] | 2. Erdgeschoss | 9.62 | 0.00 | 9.62 |
| 6 Treppe KG/EG [1] | 1. Kellergeschoss | 8.58 | 0.98 | 7.60 |

Q8: What is the total length of pipes or ducts?
BEFORE:
**0.00 m of service elements.** [1]
AFTER:
**This model has no pipe or duct elements (architectural model).** No length can be measured. [1]

Q9: What is the fire rating of the doors in the third basement?
BEFORE:
**No doors are recorded in the requested scope.**
AFTER:
**No matching level is recorded in this model.** Recorded levels: 0. Foundation (-3.24 m); 1. Kellergeschoss (-2.82 m); 2. Erdgeschoss (-0 m); 3. Obergeschoss (2.89 m); 4. Dachgeschoss (5.71 m). [1]

RESULT: F-MUNICHQ PASS; 1987854c3357862677aeaf217a8cd8636f437226; 167 tests, 45 real-file checks, 0 sample200 regressions.
