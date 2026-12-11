# F-SCANACC (Codex) — scanned plans and P&IDs: fix the failure patterns the external stress test found
Worktree /Users/akshatthapa/Workspace/wt/scanacc, branch final/scanacc (from origin/main). Read FINAL-COMMON.md first, then /Users/akshatthapa/Workspace/junction/results/external/REPORT.md, handoff/DATASETS.md, the questions files in results/external/ and scripts/external/ (datasets agent's pilot; data is git-ignored under data/external/).
Pilot (live, 40 docs, 154 q): CVC-FP scans doors 40%, windows 15%, rooms 5%; P&ID valves 42% (over-count), instruments 50%, tanks 40% (under), pumps 75%; ResPlan areas 17% (≈20–30% small: door-width scale prior). ResPlan counts are not a fair test (rendered without symbols) — ignore them.
Goal: raise these by GENERAL fixes (no dataset-specific code): scan door/window recall (detector thresholds, tiling for large scans, wall-gap openings, symbol arcs), room definition on scans (enclosed regions + labels; say how rooms were defined in the answer), P&ID symbol counting (valve over-count dedupe, tank/vessel shapes, use legend if present), scale on scans (prefer printed scale/dimension strings over door prior; flag low confidence honestly).
Protocol: split each dataset into dev / test by doc id BEFORE looking (write split to results/final/SCANACC/split.json); tune only on dev; report test once at the end, before/after, same question files. Live spend ≤ $5 total; MODELS_FAKE where possible. Do not regress sample200 (run the subset of scan/raster items before/after). Licences: CVC-FP CC BY-NC, PID2Graph CC BY-SA — evaluation only, never commit their images/data. Do not edit pipeline/pdf_* (Awais). Commit on your branch "F-SCANACC: ...". Append RESULT here with the before/after table.


RESULT F-SCANACC (2026-11-15 01:17 EET): PARTIAL
- Branch final/scanacc; last commit 90a555f700764c022dcd027e91bbac709d618eb5. Product code frozen at 436586760142dcb8c8453ac81e6b3550325f5adf.
- 63 focused tests passed (MODELS_FAKE=1, 1.50 s). Live/cached sample200 raster subset: 76/102 before and after; every numeric value identical; 168 input metadata/plan-map files identical.
- Frozen pilot test: 60 questions / 20 documents, including untouched random ext_cvcfp__1. Split recorded before inspecting drawings. Real-file origins: CVC-FP scans, PID2Graph diagrams, plus 84 CubiCasa documents in the regression run. No test tuning. Baseline budget continuation ran only the 12 missing area questions; no completed question repeated.
- Works: individually boxed P&ID symbols with overlap deduplication (18/18 test counts equal their numbered boxes); connected-interior room grouping and multilingual labels; printed room areas/scales precede door priors; single printed dimensions accepted conservatively; failed tiles preserve overview detections; unscaled areas withheld and room definitions stated as estimates.

| Frozen test (exact counts; areas within 10%) | n | Before | After |
|---|---:|---:|---:|
| CVC-FP doors | 10 | 3/10 | 3/10 |
| CVC-FP windows | 10 | 1/10 | 1/10 |
| CVC-FP rooms | 10 | 0/10 | 2/10 |
| P&ID valves | 6 | 3/6 | 3/6 |
| P&ID instruments | 6 | 2/6 | 4/6 |
| P&ID tanks/vessels | 5 | 2/5 | 1/5 |
| P&ID pumps | 1 | 0/1 | 0/1 |
| ResPlan areas | 12 | 6/12 | 0/12 |

- Counts overall: 11/48 -> 14/48; all numerical questions: 17/60 -> 14/60 because all 12 unscaled ResPlan areas are now withheld (the images carry no printed scale/area). No area-accuracy gain claimed. Room mean absolute error: 3.2 -> 3.3 despite the exact-count gain.
- Valve mean absolute error: 2.50 -> 0.83; instruments: 6.67 -> 1.33. P&ID model cost for the same 18 questions: $0.630008 -> $0.141254. Total logged live spend for the entire row: $2.600284.
- BLOCKED: door/window recall did not improve safely. Generic tiled union, higher-box recovery and expanded prompts failed dev/regression checks (sample200 76 -> 72); calibrated defaults restored, SCAN_RECOVERY=0 by default. Vessel exact accuracy declined 2/5 -> 1/5; further work required, no gain claimed.
- Results/reproduction: results/final/SCANACC/{summary,validation,test_comparison,split,test_freeze}.json and raw rows; scripts/final/scanacc_{eval,prepare,test_once}.py. Evaluation covers the pilot_test subsets, including 10 of the full CVC split's 61 test documents. Licensed images/data, weights, secrets and shared artifacts were not committed.
- CROSS-FILE: shared engine/answer.py, engine/rastersanity.py, engine/recount.py; deploy path server/vlm_planmap.py and server/tests/test_scanacc_planmap.py.
- NEEDS-AWAIS: none.
- NEEDS: Integrator merge/deploy branch; regenerate permitted raster plan maps to apply room grouping to existing documents. Keep experimental opening recovery disabled; vessel accuracy remains unresolved.

## RESULT SCANACC2 (branch final/scanacc2, commits 4e963a6, ad2fcea; not pushed)
- Salvaged: P&ID symbol boxing with dedup, connected-interior room grouping with multilingual labels, printed room area/scale precedence. Dropped: unscaled-area withholding, tiled door/window recovery, recount SCAN_RECOVERY.
- Gate: sample200, MODELS_FAKE=1, 200 questions before (dbad97f) vs after: 117 correct / 30 wrong / 40 abstained / 13 unscored in both; correct-to-wrong = 0. ResPlan area (24 questions, fake mode): abstained in both before and after, so uninformative; the withholding code is not ported, so ResPlan behaviour is unchanged by construction. Live check not run.
- Detector accuracy: no improvement found, so none claimed. Dev split n=115 (exact accuracy, current production settings): door 0.461, window 0.470, toilet 0.817, sink 0.217, shower/bathtub 0.130. Per-class cuts, gap merge, seg-opening gating, collinear merge, 768 input all did not beat these; TTA on 62 drawings was noise-level. Test split and blind file not run, since there is no change to confirm.
- Cause: real openings fragment into pieces at confidence 0.54 to 0.7, and false blobs have the same confidence; raw totals match gold. See results/final/SCANACC2/constants.json and research.md.
- Scope check (PARTIAL): gold is from the SVG Door and Window classes, which the official heads also merge; raw totals match gold, so a scope gap is not indicated. A per-document scope vs detection split was not measured (no reliable positional gold; registration precision 0.12 to 0.3). Final commit 14580e5.
- Round 2 (dev n=115): nested suppression no change; upscale to 1280 worse on windows (0.470 to 0.383 all, 0.535 to 0.423 on the 71 small inputs), doors unchanged. Neither adopted, production unchanged. Rotations not run. Commit d644bb1.
- Round 3 (all classes): resize and nesting no class improves reliably. Sink cut 0.8: dev 0.217 to 0.443, test 0.275 to 0.400, but sample200 gate shows 6 correct-to-wrong (combined kitchen+bathroom sink convention differs from the dev gold), so reverted. Commit 04de023.
