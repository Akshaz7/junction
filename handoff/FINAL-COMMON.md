# FINAL STRETCH — common rules for every worker (Claude and Codex)

Junction 2026, Team RS3, product "Stoa Pro": ask natural-language questions about construction drawings and BIM models; every answer shows proof (numbered boxes in 2D, glowing items in 3D/AR) and a "How we know" evidence card with a confidence label (Verified / Cross-checked / Estimate + %).
Hard freeze Sun 15 Nov 07:00 Finland time. Run `date` at the start of every step. Aim to have your row merged-ready by 03:00, polished by 05:00.

## Who the judges are and what they want (Stoa's founders, said to us tonight)
- "Focus on the more complex drawings, and doing those correctly." Large buildings: many sheets, building services (pipes, ducts, electrical, fire), structure, schedules.
- Answers must be "100% verifiable, not making anything up from the source". A count used to order material must come with proof, not a bare number from an AI.
- They liked "evidence + confidence". Low confidence is fine if it is honest and says what to check.
- Users are site managers and technical-office staff: plain English, no jargon (never show IfcFlowSegment, GUIDs, "DN0", internal ids). Answers: bold one-line answer, then at most 3–4 short bullets.
- Judging: accuracy, visual verifiability, creativity, low inference cost. Code first (plain code over the plan map / IFC index is exact and free), small model next, large model last.

## GENERAL, NOT FILE-SPECIFIC (Ash, most important rule)
The real test: the judges will upload their own complex, unseen files (large buildings, any format: IFC, DXF/DWG, PNG/JPG scans, PDF). Every fix must be general:
- No file names, doc ids, room names, storey names, counts or coordinates in code paths. Thresholds come from units/physics (door widths, DPI, IFC units), never from one file.
- Handle every IFC schema (IFC2x3, IFC4, IFC4x3), any authoring tool (Revit, ArchiCAD, Tekla...), any language of labels (English, Finnish, German, Swedish at least), metric and imperial units, missing data.
- Prove generality: test on at least 3 different real files of different origin, and include one file you did NOT look at while developing (pick it at random from data/ before you start, write its id in your report, test it only at the end).
- When data is missing or the file is odd: say so plainly, never guess, never crash.

## Read first
CLAUDE.md, CONTRACT.md, AGENTS.md, LESSONS.md, GOTCHAS.md, DECISIONS.md (last 40 lines). Then your own brief handoff/F-<NAME>.md.
Key code: engine/answer.py (router), engine/analytics.py, engine/solvers/*, engine/reader/agent.py, engine/reasoning.py + engine/reasoning_parts/* (evidence card), engine/explain.py, server/*.py routes, web/src/components/*, web/src/viewer3d/*.

## Workspace rules (IMPORTANT — many workers run at once)
- You work ONLY in your own git worktree on your own branch (path and branch are in your brief). Never touch /Users/akshatthapa/Workspace/junction (the main tree) except to read. Never `git checkout`/`stash`/`reset --hard` in someone else's tree.
- In your worktree you MAY `git add` your files and `git commit` on YOUR branch (messages start with your row ID, e.g. `F-MEP: pipe types by code`). Never push to main, never force-push, never rewrite history. The INTEGRATOR merges branches into main.
- Git-ignored data (artifacts/, data/, weights/, tools/, logs/, .env, .venv, web/node_modules) is SYMLINKED into your worktree from the main tree and shared by all workers: never delete or rewrite shared files; write artifacts only where your brief says so. results/ is tracked: write your outputs under results/final/<NAME>/ in your worktree and commit the small JSON. All handoff files live in /Users/akshatthapa/Workspace/junction/handoff/ (absolute path; append your RESULT there).
- Stay inside the files your brief owns. If you need a change elsewhere, make the smallest possible edit, and list it under `CROSS-FILE:` in your report so the integrator can resolve conflicts. Prefer new modules + a one-line hook over editing big shared files.
- Use /Users/akshatthapa/Workspace/junction/.venv/bin/python. Web: symlinked node_modules; `npx tsc --noEmit -p .` and `npx vitest run <your tests>`.
- Heavy jobs (bench, IfcConvert, Playwright, bulk inference) only via scripts/heavy.sh (max 2 at once machine-wide). Machine: 24 GB Mac; keep processes small; one browser max.
- Tests: `MODELS_FAKE=1` for unit tests. Live model calls only through engine/models `call()`; total live spend for your row ≤ $3. Quick checks on sample200 subsets; a full bench only if your brief says so.
- Never print or copy keys, never commit .env*, data/, refs/, weights/, artifacts/, logs/, model files, files >10 MB. No GPL/AGPL deps (no ultralytics, no PyMuPDF). Never copy refs/stoa-hero/source/ code.
- No per-document hard-coding. Judges upload unseen files: general code only. Never tune on held-out drawings (data/sets/heldout_docs.txt).
- Honesty: numbers only from real runs. No data → say so. Never invent rules, sources or values.
- PDFs are OUT of scope for everyone except Awais (separate team member). Do not edit pipeline/pdf_planmap.py or PDF ingest. If your feature needs something from PDFs, define a clean hook (function name + signature + expected return) and put it under `NEEDS-AWAIS:` in your report; make your code work without it.
- Every new kind of answer must carry evidence: citations with item_ids/boxes, and it must produce a sensible `reasoning` card (check engine/reasoning_parts handle it; add a step there only via a small, tested change).
- Max 3 attempts on any one failing approach, then pick another approach or mark the sub-item `blocked` with one line why.
- No emojis anywhere in UI or answers. Keep the web app's existing type ramp, tokens and components (web/src/styles/tokens.css, app.css). Look at how existing screens are built and match them exactly.

## Done = report
Append to your brief file a block:
```
RESULT <NAME> (<time>): PASS|PARTIAL|BLOCKED
- what works (with numbers: tests passed, questions answered before/after)
- branch + last commit hash
- CROSS-FILE: files outside your ownership you touched
- NEEDS-AWAIS: (if any)
- NEEDS: anything the integrator must do
```
Then stop.
