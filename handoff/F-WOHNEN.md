# F-WOHNEN (regression from the accuracy merge; URGENT, small). Read FINAL-COMMON.md first.
After the Swiss DXF accuracy changes (acc-units / acc-vector / acc-value, plus the rebuilt DXF plan maps), "How many rooms labelled 'Wohnen' are there on this floor?" regressed:
(a) it answers "There are 3 rooms on this floor plan": the label filter is lost and every room is counted;
(b) on another drawing it gives 9 where gold is 8: an over-match, e.g. the label filter now also matches unit tags (Wohnung / Whg.) or multi-label rooms.
Reproduce on this development drawing (allowed): swiss_dwellings__site236-bldg436-floor1710 | How many rooms labelled 'Wohnen' are there on this floor? | gold 1 | now 3
NEVER open docs in /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/scratchpad/bench/forbidden_heldout_docs.txt.
Fix generally in the parser/solver (engine/router/parser.py, engine/solvers/filters.py, solve.py, apartment.py). A room-label question must filter by exact room-label match and never by unit tags. Add pytests. MODELS_FAKE sample200: 0 correct-to-wrong. Also run the Swiss count questions for 10 other development Swiss drawings that have 'Wohnen'/'Zimmer'/'Bad' label questions in data/sets/questions_en.full.jsonl (not forbidden): before == after or better. Commit "F-WOHNEN: ..."; append RESULT. Target 25 min.

RESULT F-WOHNEN (2026-11-15 03:17:42 EET): PASS
- Exact room-label matching excludes compound labels, inferred types and unit tags; explicit labels cannot be lost to drawing-title scope. Straight/curly quotes and internal apostrophes supported; citations and How we know preserved.
- Reproduction swiss_dwellings__site236-bldg436-floor1710 / Wohnen: before 3, after 1, gold 1.
- 152 pytests passed. MODELS_FAKE sample200: 148/200 correct before and after, 0 correct-to-wrong (also 0 correct-to-abstained/error), 0 errors, $0 model spend; five data origins covered.
- 10 other randomly selected development Swiss drawings: all 19 Wohnen/Zimmer/Bad count questions unchanged and correct. Including reproduction: 21/22 -> 22/22 correct. Reserved unseen drawing swiss_dwellings__site674-bldg1435-floor6271 selected before code changes, inspected only in final validation: 2/2 correct. Total Swiss after: 24/24. Forbidden-document list excluded throughout; no training or shared artifact writes.
- Branch final/wohnen; commit 6d2162986d0238aa9140e67c7d756ce557547e7d (F-WOHNEN: match explicit room labels exactly and exclude unit tags).
- Report and reproducible validation: results/final/WOHNEN/comparison.json; engine/tests/validate_wohnen.py (via scripts/heavy.sh). Tests: engine/tests/test_room_label_counts.py plus existing solver/router/Swiss/apartment/identifier suites.
- CROSS-FILE: none; only assigned engine files/tests and results/final/WOHNEN outputs committed. web/node_modules not staged or committed.
- NEEDS-AWAIS: none.
- NEEDS: integrator merge final/wohnen / 6d21629.
