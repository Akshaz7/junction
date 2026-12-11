# F-EVFIX (Codex) — the evidence card must never contradict the answer

Worktree: /Users/akshatthapa/Workspace/wt/evfix on branch final/evfix (from main). Read FINAL-COMMON.md first.
Bug seen on a scanned plan (cubicasa5k__colorful-10052, "How many doors are there?"): headline "There are 6 doors on this floor plan. [1]", card: "1 Read 1 marked region of the scanned drawing [1]" / "2 Checked A second, independent look counted 6; kept the 4 boxed — differs" / "Estimate · 70%". The numbers disagree (6 vs 4 boxed vs 1 region) and "Read 1 marked region" is meaningless to a site manager. The founders said a 1% error on a big project is very bad and evidence must be quantified — a card that contradicts its own answer is the worst case.
Do (engine/reasoning.py, engine/reasoning_parts/*, engine/recount.py reconcile, engine/answer.py where the headline is chosen):
1. Find the root cause: which number is the answer (6 from the recount? 4 from the plan map?) and why the citation/boxes do not match it. Rule: the headline number, the number of numbered boxes on the drawing, and every number in the card must agree, or the card must say exactly why they differ ("Found 4 doors marked on the drawing; a second, independent look counted 6, so 2 are not boxed yet — check the drawing around boxes 1–4") and the headline must then follow the stated policy (say which count it reports and why).
2. Add an invariant check in engine/reasoning.py: before returning, compare numbers in the headline vs Found/Checked steps vs citation count; on a mismatch, rewrite the card to the honest explanation above and lower confidence, never silently ship a contradiction. Unit tests for the invariant.
3. Remove meaningless steps like "Read 1 marked region" (or turn them into what was actually found).
4. Audit: run 60 varied questions over raster, DXF and IFC docs (MODELS_FAKE where possible, ≤$1 live) and list every card where numbers disagree before/after into results/final/EVFIX/audit.json. Zero contradictions after.
Owns: engine/reasoning.py, engine/reasoning_parts/*, small changes in engine/recount.py / engine/answer.py (CROSS-FILE), tests.


RESULT F-EVFIX (2026-11-15 00:13:46 EET): PASS
- Fixed root cause: recount-generated item IDs were absent from saved plan-map lookups, so Found counted a citation group; Checked mislabeled the original plan-map count as the current boxed count. Recount citation labels also kept the old number.
- Final count invariant uses returned boxes and document-scoped citation item links, including existing route cards and failed optional card factors. Keeps the selected source count; explicitly explains missing boxes and independent recount differences, lowers confidence, preserves comparison operands and answer scope. No per-document production logic.
- Validation: 146 targeted tests passed; 60 real questions over 41 files (20 raster / 20 DXF / 20 IFC); 60/60 API schema validations; unexplained numerical contradictions 12 -> 0; all card issues 20 -> 0. Mocked 4-plan / 6-recount regression also passes. Audit: results/final/EVFIX/audit.json. Live spend $0.
- Random unseen file reserved before implementation and tested only in the final audit: ifc_models__bsc-clinic-clinic-plumbing. Audit evaluates consistency, not interpretation accuracy; no data/artifact rewrites or training.
- Branch: final/evfix; last commit: d6b3c396c020dc01da4e9c266df5059f9a413107. Commits: 943368c, f8b1797, d6b3c39 (all F-EVFIX:).
- CROSS-FILE: engine/answer.py only (12-line recount evidence/label, single-page guard and trace changes); remaining production changes are in owned reasoning files, plus tests and results/final/EVFIX/.
- NEEDS-AWAIS: none.
- NEEDS: integrator merge final/evfix; reproduce audit with scripts/heavy.sh /Users/akshatthapa/Workspace/junction/.venv/bin/python results/final/EVFIX/audit.py after. The full test command is recorded in audit.json.
