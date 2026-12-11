# BREAK-QA: question torture test (API, no browser)
Ask ~60 questions through the API across doc types: IFC (ifc_bench__ac20-arc, Munich uploads__city-house-munich-arc-*, an MEP/plumbing IFC from /api/docs), Swiss DXF (swiss_dwellings__*), vector PDF, CubiCasa scans (cubicasa5k__*), ResPlan.
Mix: counts (doors, windows, toilets, sinks, rooms, stairs, walls), areas (room, apartment, total, net/gross), lengths (longest wall, total wall length, baseboard), properties (fire rating, materials, storeys), MEP (pipes, ducts, lengths), descriptive ("what is this file", "summarise"), compound ("what is this file and how many doors"), two-doc comparisons, ambiguous ("how big is it"), impossible ("what colour is the roof"), typos, imperial units ("in square feet"), Finnish/German room names, follow-ups in the same chat ("and on the second floor?").
For each, check: is the bold answer right or honestly abstaining? value field set? citations present? confidence label present? cost? latency? Cross-check numbers yourself where you can (planmap JSON in /Users/akshatthapa/Workspace/junction/artifacts/<doc>/, IFC via ifcopenshell in .venv).
Save a CSV of all Q/A at wt/break/qa/answers.csv.

START 05:16 EET (2026-11-15): API-only QA; live build b55d136, health/db/models true, 397 visible docs. Forbidden held-out list loaded and excluded. Raw answers and CSV will be saved in /Users/akshatthapa/Workspace/wt/break/qa/. ResPlan is absent from live /api/docs; no ResPlan request will be fabricated.

FINDING 1 [P1] Correct IFC net areas are falsely flagged as inconsistent with gross footprints
- Repro: doc ifc_bench__ac20-arc; question "What is the area of room 001?"; chat b504ad0b-e584-4798-ba27-37a9a1811491 (also total net/gross questions in this chat).
- Expected vs got: room 001 stores net 23.9008 m² and gross 24.64 m²; its geometry is 24.64 m², so gross geometry agrees with gross quantity. Got "The area of room 001 in this model is 23.90 m²" followed by "1 stored room area(s) differ from the measured footprint by over 2%; check the model." The reasoning labels this "Cross-checked" (80) and says net areas disagree. All 82 rooms are incorrectly flagged by the same net-vs-gross comparison.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/009.json (also 007.json, 008.json); local_facts.json; artifact elements.json room 3UEb2iq7D2tOgbX6Mufs$X. Trace itself says "Footprint agrees with gross floor area; it does not independently measure the declared net area."
- Suspected area: engine/reasoning.py room area cross-check / IFC area validation.

FINDING 2 [P0] "What is the longest wall?" answers a wall count and falsely claims lengths are unavailable
- Repro: doc ifc_bench__ac20-arc; exact question "What is the longest wall?"; chat b504ad0b-e584-4798-ba27-37a9a1811491.
- Expected vs got: identify longest wall (41.7 m in local elements.json, wall 2udBPbKibCZ8zbfpJmtDTM; other ties possible), or honestly abstain. Got value=121, unit=count, abstained=false, confidence=.69, and "The facts don't show the longest wall ... They list only wall counts by type ... To find wall lengths, open Data and choose Ask about it" despite a selected model. The next question "What is the total wall length?" correctly reports 1166.0 m across 121 walls in the SAME chat.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/011.json and 012.json; local_facts.json.
- Suspected area: question routing sends a length superlative to document description/library facts instead of the wall-length solver.

FINDING 3 [P1] Multi-room area answer emits numbered references that do not exist in citations
- Repro: doc ifc_bench__ac20-arc; question "What is the total gross floor area of all rooms?"; chat b504ad0b-e584-4798-ba27-37a9a1811491.
- Expected vs got: every inline source number resolves to the cited room/page. Got "Dachboden-2 403: 201.8 m² [81]", "Dachboden-1 402: 201.8 m² [82]", "Seminarraum 006: 132.2 m² [10]" but citations contain only n=1..5 (one per storey). 24 of 25 listed references have no citation entry; box labels are 1..82 but the answer renderer only looks up citations.n, so most references render as inert text.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/008.json; local web/src/components/answer-card.tsx InlineText lines 31-36 confirms citations.find(n===number). API-only test; no browser assertion.
- Suspected area: engine evidence grouping coalesces per-room citations by page without rewriting text references or preserving item-reference lookup.

FINDING 4 [P0] Toilet fixture count silently counts WC rooms; missing sink classification becomes definite zero
- Repro: doc ifc_bench__ac20-arc; question "How many toilets and sinks are in this building?"; chat 9063c971-13fd-4067-a602-9a09bbfcc646.
- Expected vs got: count classified toilet/sink fixtures, or disclose that only WC rooms are identified and fixture count is unknown. Got "There are 8 toilets and 0 sinks in this model", value={"toilet":8,"sink":0}, abstained=false. Every one of the 8 cited "toilet" IDs is actually IfcSpace (e.g. 1nsRm1QQb1xwWpzzFR7Ax3: room 009, long_name WC Herren), not a sanitary fixture. Citation labels even say "2 rooms" per floor. The model has 253 furniture objects with generic Kubus types, so absence of a sink kind does not establish no sinks.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/006.json; local artifacts/ifc_bench__ac20-arc/elements.json. Reasoning further claims "8 toilets and 0 sinks marked on the drawing, each with a numbered box".
- Suspected area: engine/solvers/solve.py kind/subtype matching substitutes WC rooms for toilet fixtures, and zero-count handling treats missing semantic classification as absence.

Evidence corrections: QA START was actually 05:12 EET (03:12 UTC); initial 05:16 timestamp was a transcription error. Finding 4 example room 009 is WC Damen (room 008 is WC Herren); both are IfcSpace, conclusion unchanged.

FINDING 5 [P0] Swiss DXF duplicate source geometry inflates door/window counts at 95% confidence
- Repro: doc swiss_dwellings__site1000-bldg2082-floor9385; questions "How many doors are there?" and "How many windows are there?"; chat aa9c900a-2554-48c8-8f2d-2d1b32183e5c.
- Expected vs got: count distinct physical openings or flag duplicate geometry. Got "36 doors" and "28 windows", confidence=.95. Live planmap has only 29 distinct door polygons/bboxes and 26 distinct window polygons/bboxes: seven door pairs and two window pairs are EXACTLY coincident on the same page. Example door-7/door-34 have the same four polygon vertices and bbox [1343.5,931.4,1373.9,938.2], with different DXF handles 16D/1A3; window-8/window-28 similarly coincide (handles 10A/11E). This counts duplicate CAD entities as extra physical objects.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/025.json, 026.json; live-swiss-planmap.json fetched from live GET /api/docs/{doc}/planmap/1. Door duplicate pairs: 7/34, 9/33, 19/35, 20/31, 22/32, 28/30, 29/36; windows 8/28,20/27.
- Suspected area: pipeline/dxf.py extraction and same-kind geometric deduplication before count/evidence.

FINDING 6 [P0] Natural compound question crashes the live answer schema (route="multi")
- Repro: doc ifc_bench__ac20-arc; exact question "What is this file and how many doors are in it?"; chat b0609e94-a996-490a-9d56-7b4ffedc8723.
- Expected vs got: describe the file and report the verified 77 doors. After 12.3 s, HTTP 200 SSE ends with error and NO answer: "engine failed: 'multi' is not one of ['index', 'planmap', 'vlm', 'hybrid']"; validator points at instance['route']='multi'.
- Evidence: /Users/akshatthapa/Workspace/wt/break/qa/raw/024.json (full SSE and error), answers.csv row id=24.
- Suspected area: engine multi-question answer merger emits route multi; server/schemas/answer.schema.json validates only the four contracted routes.
