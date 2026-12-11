# F-EVQA (Codex) — keep the evidence honest: audit every card, repeatedly
Worktree /Users/akshatthapa/Workspace/wt/evqa, branch final/evqa (from final/evbase). Read FINAL-COMMON.md and F-EVIDENCE-COMMON.md first.
Build scripts/evidence_check.py: run ~200 varied questions (sample200 + data/junction-dataset-preview/questions.jsonl + the judge sets in results/final/QA if present; all formats except PDF internals) through engine.answer.answer (MODELS_FAKE=1 where code routes suffice; ≤ $3 live per full run) and check by code: headline numbers == calc.result; Σ calc.rows reconciles; every source resolves (doc, item_id exists, bbox inside page); units explicit; margin present for every measured number and its pct is plausible; card text never contradicts the numbers (the F-EVFIX bug class); no jargon/ids in text; confidence label consistent with the data source rules. Output results/final/EVQA/run-<time>.json + a top-30 failure list naming the owning worker (F-CALC, F-SCALEPROOF, F-XCHECK, F-EVFIX). Re-run every ~45 min against a scratch merge of final/calc + final/scaleproof + final/xcheck + final/evfix (git worktree in /tmp-like scratch inside your worktree dir; never edit their trees) and append a status line here. Do not fix their code; report.

STATUS F-EVQA 20261115-000947: scratch merge INCOMPLETE; 199 questions; {'fail': 178, 'not_numeric': 21}; $0.00; results/final/EVQA/run-20261115-000947.json.

NEEDS: Scratch merge of final/calc 8664b22 + final/scaleproof c9abe6a + final/xcheck 8534d55 conflicts with final/evfix 943368c in engine/reasoning.py and engine/reasoning_parts/confidence.py. No worker code was changed; run-20261115-000947.json is explicitly an incomplete 3-branch snapshot. Integrator must reconcile hooks before a complete audit.

STATUS F-EVQA 20261115-001627-014636: scratch merge complete (final/evfix); 199 questions; {'fail': 192, 'not_numeric': 7}; $0.00; results/final/EVQA/run-20261115-001627-014636.json.

STATUS F-EVQA 20261115-001518-103253: scratch merge INCOMPLETE (final/evfix); 199 questions; {'fail': 192, 'not_numeric': 7}; $0.00; results/final/EVQA/run-20261115-001518-103253.json.

STATUS F-EVQA 20261115-001516-946608: scratch merge INCOMPLETE (all four evidence branches); 199 questions; {'fail': 98, 'pass': 94, 'not_numeric': 7}; $0.00; results/final/EVQA/run-20261115-001516-946608.json.

STATUS F-EVQA 20261115-001936-377200: scratch merge INCOMPLETE (all four evidence branches); 200 questions; {'fail': 95, 'pass': 97, 'not_numeric': 7, 'uncheckable': 1}; $0.00; results/final/EVQA/run-20261115-001936-377200.json.

STATUS F-EVQA 2026-11-15 00:26 EET: confirmed actionable categories on the 3-branch snapshot: F-CALC numeric text routes have no calc/margin; secondary headline room counts absent from calc.result; two gross-floor totals do not reproduce the stated rounding. F-EVFIX count/box explanations still need the conflicted merge. Earlier source-link/model-label/per-item percentage findings include checker false positives; final authoritative report follows after the mandatory heavy slot clears.

STATUS F-EVQA 20261115-002244-547745: scratch merge complete (final/calc, final/scaleproof, final/xcheck); 199 questions; {'fail': 78, 'pass': 114, 'not_numeric': 7}; $0.00; results/final/EVQA/run-20261115-002244-547745.json.

RESULT F-EVQA (2026-11-15 00:36 EET): PARTIAL
- Implemented scripts/evidence_check.py + scripts/evidence_repeat.py; 86 unit tests pass; Ruff passes. Only assigned scripts/tests and results/final/EVQA changed; no engine code fixed. All commits start F-EVQA:.
- Evaluated 200 distinct cases over IFC/DXF/raster and 4 real origins: authoritative 199-case audit = 114 pass, 78 fail, 7 nonnumeric; one separately reserved blind case = uncheckable. MODELS_FAKE=1, total live spend $0; 47 authoritative responses use fake fallbacks, so this is evidence QA, not live-model accuracy.
- Same 199 questions before/after; all 163 overlapping artifact hashes unchanged. Missing-calc findings 192 -> 15. Final top-30 with worker owners: results/final/EVQA/run-20261115-003400-rechecked.json. Entry point: results/final/EVQA/summary.json. Comparison replay used unchanged source hashes and made no engine calls.
- Confirmed groups: F-CALC secondary headline counts absent from result (42), model-source references without recorded calls (33), missing numeric-text calc/margin (15 each), unreproduced floor-total rounding (2). F-EVFIX unexplained count/box differences (6), confidence with disagreeing checks (5), meaningless region step (1). Earlier checker false positives are explicitly superseded in the reports.
- Blind: cubicasa5k__high-quality-5815, randomly reserved before development; first tested last in the 200-case run, never retested or tuned. Its headline could not be parsed safely, so no pass is claimed. Judge QA sets absent; no PDF internals or live-reader accuracy tested. Selected structured corpus had no DWG/SVG/JPEG-specific case.
- branch final/evqa; last commit c5e2a216b838f6d5a12ef92c80c119a70b497ab2.
- CROSS-FILE: none outside assigned scope (requested shared handoff append only).
- NEEDS-AWAIS: none; PDF internals excluded.
- NEEDS: four-branch integration blocked after 3 merge attempts: final/evfix conflicts in engine/reasoning.py and engine/reasoning_parts/confidence.py. Resolve hooks in integration; authoritative audit covers calc + scaleproof + xcheck only. Re-run once with /Users/akshatthapa/Workspace/junction/.venv/bin/python scripts/evidence_repeat.py, or add --watch for 45-minute repeats. Driver acquires heavy.sh per audit; do not double-wrap it. No watcher or scratch worktree left running.
