# F-SCALES (Codex) — several scales on one sheet (raster and DXF; not PDF)

Worktree: /Users/akshatthapa/Workspace/wt/scales on branch final/scales (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


Large sheets mix a 1:100 plan with 1:20 / 1:50 details, each with its own printed scale ("1:20", "M 1:50", "SCALE 1:100") near its title. Today we assume one scale per drawing (plan map `scale` dict: {m_per_px, method, confidence, evidence}).
Do: detect viewports/regions (large blank gutters, frames, title text with a scale), give each region its own scale (printed ratio + DPI for raster; DXF: viewport/block units), store as plan map `regions:[{bbox, scale, title}]` without breaking the existing single `scale` (keep it = main plan region). Measurements of items inside a detail region use that region's scale. Evidence: Measured step names the scale used ("detail 'Section A' at 1:20").
Find real multi-viewport sheets in our raster/DXF data (habs, opening_design rasters, swiss DXFs, wikimedia); report on 3. Tests with real and synthetic plan maps. If no real sheets have mixed scales, say so and keep the feature tested on synthetic data only.
Owns: engine/scales.py (new) or engine/units.py, pipeline scale code for raster/DXF (grep scale in pipeline/), tests. Not pipeline/pdf_planmap.py.

PAUSED 22:18 by LEAD: Codex worker stopped; all its work so far is in WIP commit 1906d78 on final/scales (worktree /Users/akshatthapa/Workspace/wt/scales). To resume: read this brief, `git -C /Users/akshatthapa/Workspace/wt/scales log --stat -3`, and the tail of /Users/akshatthapa/Workspace/junction/logs/F-SCALES.log for its last step; continue from there.


RESULT F-SCALES (2026-11-14 23:10 EET): PARTIAL
- Recovered WIP, compiled all changed runtime modules; 181 engine tests pass (including 40 scale tests), plus 4 upload tests pass / 1 unrelated DB test deselected. Ruff and git diff --check pass. No live model calls added.
- Per-view raster scale regions, metric/imperial labels, DPI preservation, DXF block units/transforms, explicit-layout paper viewport hook, local item/reader/take-off/baseboard measurements and named scale evidence are implemented. Unknown or conflicting calibration stays unavailable. Resume fixes reject intersecting view frames and remove pixel-derived lengths even when a printed area is retained.
- Real validation: 4 files across HABS, Swiss Dwellings, Opening Design and Wikimedia; all processed without crash. Reserved unseen file wikimedia/37526373.jpg was inspected only in final validation (42 OCR words, no scale anchor/DPI). Existing quantities preserved on 355 items from 2 real stored maps; source bytes unchanged.
- LIMIT: no verified mixed-scale measurement on a real sheet. HABS has conflicting scale labels with no verified boundary/DPI; Opening Design has 6 block regions but missing units; Swiss has no detail regions. Numeric mixed-view correctness is synthetic-only. Existing DXF renderer is modelspace; paperspace calibration is an integration hook. Existing 3D extrusion still uses the global sheet scale.
- branch final/scales; last commit 1906d78cdfa9ac81a3a9a0b93e300c2f2c99a612 (the forced WIP). No new commit: two git add attempts failed with sandbox denial creating junction/.git/worktrees/scales/index.lock (Operation not permitted). Modified engine/scales.py and engine/tests/test_scales.py remain in this worktree; results/final/scales/resume.patch captures both changes against WIP.
- CROSS-FILE: existing WIP hooks in engine/analytics.py, engine/complex_q.py, engine/reader/tools.py, engine/reasoning_parts/checked.py, engine/reasoning_parts/measured.py, engine/solvers/data.py, engine/solvers/solve.py, engine/takeoff.py, server/ingest_job.py. No further cross-file code edits during resume.
- NEEDS-AWAIS: optional PDF integration hook pipeline.scale_regions.annotate_planmap(pm, words, image=None, dpi=None, frames=None) -> copied plan map with regions. words use text/bbox_px; frames are page-pixel boxes. PDF ingest was not changed; raster/DXF work without this integration.
- NEEDS: integrator commit engine/scales.py, engine/tests/test_scales.py, results/final/scales/report.json, results/final/scales/real_files.json, results/final/scales/unseen_final_file.json and results/final/scales/resume.patch on final/scales (F-SCALES: prefix), then merge. Do not stage the environment symlinks. Full evidence and limitations: results/final/scales/report.json.
RESULT: F-SCALES PARTIAL — 185 targeted tests pass; real mixed-view accuracy unverified; new commits blocked by sandbox Git metadata permissions.
