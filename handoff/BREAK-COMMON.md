# BREAK SWARM: try to break the live app (05:15, Sun 15 Nov). REPORT ONLY.

Live web: https://stoa-pro.vercel.app. Live API: https://obviously-present-piglet.eur-1.aiven.app (GET /api/health, /api/docs, POST /api/chats, POST /api/chats/{id}/messages, GET /api/chats/{id}, GET /api/docs/{doc}/items/{item}, /api/docs/{doc}/scene, /api/docs/{doc}/markup, uploads: read server/*routes*.py).
Freeze 07:00. You have ~45 minutes. Write findings as you go; do not wait until the end.

Judging (25% each): ACCURACY, VISUAL VERIFIABILITY (every answer shows proof: numbered boxes 2D, glowing items 3D/AR, "How we know" card, Show calculation), CREATIVITY, LOW INFERENCE COST. Judges are Stoa's founders: they will upload their own complex unseen files (large buildings, MEP, scans, PDFs) and want answers that are 100% verifiable, never made up, honest when unsure, plain English.

## Rules
- DO NOT FIX CODE. Do not commit, push, or edit anything under /Users/akshatthapa/Workspace/junction except appending to your own handoff file. Claude fixers act on your findings.
- Work in /Users/akshatthapa/Workspace/wt/break/<yourname>/ (create it) for scripts and screenshots.
- Playwright: /Users/akshatthapa/Workspace/junction/web/node_modules/@playwright/test/index.mjs, headless, ONE browser at a time, close it. Viewport 1440x900 unless testing sizes.
- Prefix every chat title you create with "break-" so they can be found. Keep uploads small unless your brief says otherwise. Rate limit is 120 req/min/IP shared by all workers: keep to ~20 req/min.
- Never print keys or the DB URL. Never use held-out docs listed in /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/scratchpad/bench/forbidden_heldout_docs.txt.

## Finding format (append to /Users/akshatthapa/Workspace/junction/handoff/<YOURNAME>.md as soon as found)
FINDING <n> [P0|P1|P2] <one-line title>
- Repro: doc id + exact question / exact clicks (+ chat id)
- Expected vs got (quote the answer; numbers)
- Evidence: screenshot path / API snippet
- Suspected area: file/function if obvious
P0 = wrong number or crash or broken flow a judge will hit; P1 = misleading/ugly/confusing; P2 = polish.
Every ~10 minutes append a line "PROGRESS hh:mm: n findings". At the end append "RESULT: <counts by severity>, top 3".
