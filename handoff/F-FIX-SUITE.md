# F-FIX-SUITE (Codex) — fix the failing cases in Awais's 125-case judge suite

Worktree: /Users/akshatthapa/Workspace/wt/fix-suite on branch final/fix-suite (from main). Read FINAL-COMMON.md first.
Source of truth: /Users/akshatthapa/Workspace/junction/handoff/AWAIS-SUITE.md (Awais's suite: every case with question, document, expected answer, verdict, and our live answer; plus his priority list mapping failures to fixes). It ran against an older build: first RE-RUN every case locally against current main (engine.answer.answer, ≤ $3 live total; MODELS_FAKE=1 for code routes) to get today's baseline, save results/final/FIX-SUITE/baseline.json.
Then fix the failures with GENERAL code (judges upload unseen files), biggest groups first: Stoa low-res sheets (7/25), scans (1/6), no-document questions (0/4), named-room lookups (e.g. "floor area of Besprechungsraum II" returned a total), filters ("rooms larger than 20 m2", "walls 300 mm thick", "offices between 12 and 25 m2"), takeoffs (door schedule by width, windows by size, slab concrete m3, tile cost follow-ups), spatial (adjacent rooms), timeouts. Never special-case a document or question text from the suite; every fix must be a rule that holds for any file. Rule: nothing correct may become wrong — re-run the whole suite + `python -m engine.bench --set sample200` (via scripts/heavy.sh, ≤ $3) before your final commit and show before/after per category in results/final/FIX-SUITE/after.json.
Owns: engine/analytics.py, engine/solvers/*, engine/textqa.py, engine/answer.py routing (coordinate: keep hooks small), tests (add a regression test per fixed group).


RESULT F-FIX-SUITE (2026-11-15 01:09:15 EET): PARTIAL
- Completed general engine fixes for storey/room filters, compound dimensions, size schedules, scoped take-offs, source one-face wall areas, unit-price follow-ups, readable sheet IDs, library sheet-set selection, IFC tags/scale, multilingual counts, room adjacency candidates, and raster fallback/completeness. No document-specific production constants; no PDF ingest edits.
- Replayed all 163 published cases (125 main + 38 edge) against immutable main 373e7ef and this branch with private input snapshots. Mechanical passes 86 -> 104, failures 19 -> 1, engine errors 1 -> 0, no passing-case regressions. 58 prose/visual rubrics remain manual_review; 14 truncated/missing-history inputs are explicitly marked reconstructions. Before/after per category and input type: results/final/FIX-SUITE/after.json.
- Remaining mechanical mismatch C08: published lab-area gold 59.1 m² versus source quantity sum 58.8984 m² (displayed 58.9); source values were preserved. No claim that all 163 cases have been independently verified.
- sample200: all 200 run before/after through heavy.sh, MODELS_FAKE=1, 138 correct -> 138 correct, 0 correct-to-wrong regressions, 13 text cases unscored, $0. Broad engine checks: final 802 passed / 10 failed; the same 10 failures reproduce on original main (755 passed / 10 failed / 3 skipped). No new failing test IDs; model-adapter tests excluded. Focused regressions and compilation passed; git diff 373e7ef HEAD --check passed.
- Generality: 4/4 real-source checks passed (ArchiCAD IFC, Revit IFC, CubiCasa raster, Swiss Dwellings DXF). Random reserved input data/full/junction-dataset/data/swiss_dwellings/site3656_bldg5636_floor24301.dxf was first opened during final validation, never used for fixes: 4 source labels = 4 answered, with citations/reasoning, $0. No model training. Logged live spend $1.393964, below $3; final replay used warm caches, so no cold-upload/SSE latency claim.
- Branch final/fix-suite; last commit a622df6bb2c93b77d81bd9450653032790c2c1c7. Source, tests, compact JSON results and final test logs committed in small F-FIX-SUITE: steps. Full validation: results/final/FIX-SUITE/validation.json. Tracked working tree clean; private .fix-suite-runtime and intermediate logs remain untracked.
- CROSS-FILE: engine/library.py (sheet-set qualifier ranking, readable IFC names without internal IDs); engine/units.py (display exact arithmetic operands).
- NEEDS-AWAIS: none for these features; PDF internals untouched. Two inherited test_od_pdf failures are listed in validation.json.
- NEEDS: Integrator merge branch; independently grade the 58 remaining prose/visual rubrics and reconcile C08 gold with source quantities. Existing baseboard/piping/PDF/readdraw test failures remain recorded; no new failures were introduced.

## LEAD 01:58 round 2 (REGRESSION, URGENT)
The integrator reverted your merge (a622df6). With LIVE providers on sample200, 3 items went from correct to wrong. All are shower+bathtub counts:
- colorful-8759
- high-quality-architectural-11975
- high-quality-architectural-12166

12166 bedrooms also broke. The suspected cause is your solve.py/solvers change on uncertain/weak detections. Fix it generally: weak or uncertain detections must not override what the main path already got right. Reproduce these 4 with live providers (cached responses where available), keep all your earlier wins, and run the full sample200 with 0 correct-to-wrong against main's b8 rows. Commit on final/fix-suite and append RESULT round 2 with the before/after table. Target: 40 min.


RESULT round 2 F-FIX-SUITE (2026-11-15 02:17:41 EET): PARTIAL
- Fixed all 4 urgent live-provider regressions generally: missing raster classes now reach the calibrated solver/recount; uncertain room classifications cannot replace a usable filtered count. Uncertainty notes remain. No document-specific production rules.
- Full sample200, live providers enabled with warm caches: main b8 156 correct -> 156 correct; 0 correct-to-wrong/abstention regressions; all 200 numeric values and verdicts identical to b8 (13 text cases unscored). 101 focused tests passed, including 6 new tests that exercise the provider-enabled routing; compilation and diff checks passed.

| Case | Before round 2 | After round 2 | Main b8 / gold |
|---|---:|---:|---:|
| colorful-8759 showers + bathtubs | 0 | 1 | 1 |
| high-quality-architectural-11975 showers + bathtubs | 0 | 1 | 1 |
| high-quality-architectural-12166 showers + bathtubs | 0 | 1 | 1 |
| high-quality-architectural-12166 bedrooms | 2 | 0 | 0 |

- Replayed all 163 published cases: round-1 104 mechanical passes -> 103; 58 manual_review; 2 mismatches; 0 final engine errors. C08 is the inherited source/gold area discrepancy. The sole lost pass is H06: old reader promoted two uncertain automatic classifications to reach gold 3 bedrooms; the confirmed count is now 1, with 2 uncertain candidates explicitly excluded. An independent LIVE visual read found one MH bedroom and two rooms labelled H (room), without beds; their bedroom use is unconfirmed. Retaining the old scalar 3 would conflict with the requested uncertainty rule. Evidence: results/final/FIX-SUITE/round2-independent-reader.json. No claim that all earlier mechanical wins were retained.
- Round-2 logged live spend $1.651386 (< $3); final sample200 replay $0. Full suite final replay used live-provider caches, with five cache misses rerun live and recorded separately. Reports: results/final/FIX-SUITE/round2.json, round2-suite.json, round2-supplement.json; immutable b8 baseline copied to round2-b8.rows.jsonl. Warm-cache timing does not prove cold-upload latency.
- Branch final/fix-suite; source commit ce05c8c; last commit d720854890a965a976684061d2ab326623f65dfd. No origin/main merge; no web/node_modules staged; tracked working tree clean. Private snapshots/intermediate logs remain untracked.
- CROSS-FILE: none outside the assigned engine/tests/results scope.
- NEEDS-AWAIS: none; PDF ingest untouched.
- NEEDS: Integrator merge the branch; independently resolve H06's bedroom rubric while preserving the explicit uncertainty of the two H rooms. C08 source/gold discrepancy remains as in round 1.
