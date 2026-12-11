# F-PROJ-ENGINE (Claude) — Projects: backend, data model, multi-document answers

Worktree: /Users/akshatthapa/Workspace/wt/proj-engine on branch final/proj-engine (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


Read handoff/F-PROJECTS-CONTRACT.md — implement it exactly (it is shared with the web worker F-PROJ-WEB who builds against it in parallel; if you must change it, edit the contract file and add a line at the top "CHANGED: ..." ).
Do:
1. DB tables + migration, server/projects_routes.py with all endpoints, chats project_id, tests in server/tests/test_projects.py (follow how other server tests spin up the DB).
2. engine/projects/ (new package): classify(doc) — role + level for IFC (model), raster (plan/scan; level from title text, sheet text, or storey names in plan map), DXF (plan/section/elevation from layer names + title text), text docs (spec/schedule). PDF via the Awais hook in the contract (call if module exists). overview(project) — per-level totals across documents, agreements (same quantity from 2+ sources: e.g. doors on a storey from the IFC vs from the plan sheet of that level → matches/differs), coverage, mistakes from engine.mistakes.find if importable (F-MISTAKES builds it; guard the import).
3. Multi-document answers: a question over several docs must combine them correctly. CX-ENGINE left `multi_doc_total` (engine/library.py or engine/analytics.py; grep) — test_fix13.py::test_X11_across_both_models expects 141 with both documents cited; wire it into the answer path for counts/areas across docs: per-document values, then the total, each doc cited, evidence card says "Added 77 + 64 from 2 drawings". Also: "which floor has the most rooms", "doors per level across the set", "compare level 1 and level 2". Do not double count when the same building is in 2 formats (IFC + plan sheet of the same level): prefer the model for totals, use the sheet as a cross-check (agreement), and say which.
4. Seed the demo project(s) per contract (idempotent seed on startup or a script scripts/seed_projects.py).
Tests + a short live check through the local API (`make dev` may already be running on :8000 — if so use a different port for your own server instance, e.g. uvicorn on :8010 with the same env).
Owns: engine/projects/, server/projects_routes.py, server migrations for projects, server/tests/test_projects.py, scripts/seed_projects.py, multi-doc wiring in engine/answer.py (CROSS-FILE, keep minimal).

## RESULT (F-PROJ-ENGINE, resumed 2026-11-14 23:10)
Branch final/proj-engine, commit 0d5c74a (WIP) + verification commit. Contract implemented as written: migration 006_projects.sql, server/projects_routes.py (all endpoints, chats project_id), engine/projects/{roles,overview,combine,multidoc}.py, multi-doc wiring in engine/answer.py, scripts/seed_projects.py (also seeds at server start; SEED_PROJECTS=0 disables).
Tests: engine/tests/test_projects_engine.py + server/tests/test_projects.py = 26 pass; test_fix13 38 pass (X11 = 141). Full server+engine: 15 failures all pre-existing on main (test_models, test_readdraw, test_fix6 piping, test_ratelimit), none in project code.
Live (uvicorn :8010): demo projects "AC20 Institute (demo project)" 13 docs, "FZK-Haus (demo project)" 10 docs; overview in 0.1-0.6 s with per-level totals + agreements. NOTE: local DB must be seeded with `python -m server.seed` (registry) before projects seed finds the kit-* docs. engine.mistakes not present yet; import is guarded.
