# F-UIGLITCH (web, fast). Read FINAL-COMMON.md first.
Fix 3 visible glitches on prod (stoa-pro.vercel.app). Screenshots: /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/scratchpad/shots/1_calculation_panel.png and 3_graph_panel.png
1. The answer cost chip shows "$0.0054" on first render, then "$0.0000" after the document viewer opens. Find where cost is recomputed or reset; keep the answer's real cost.
2. Project Graph tab stats: the "Linked across files" and "Values agree" tiles show "–" for AC20 (13 files). Compute them from the graph stats API (same_as / agree edges), or show "0" with a tooltip when truly none. Never show a bare dash when data exists.
3. The Graph page is taller than a 1440x900 viewport, so the graph is cut off: make the canvas fit the viewport height.
Match Stoa's look (tokens, no new fonts or colours). tsc + vitest. Commit "F-UIGLITCH: ..." and append RESULT with before/after screenshots (Playwright via scripts/heavy.sh, against local make dev or the prod API). Target 30 min.


RESULT F-UIGLITCH (2026-11-15 03:10 EET): PASS
- Graph tiles now show API-derived percentages/counts, or 0 with a tooltip explaining no matches/comparisons. AC20 really has no same_as/agrees/differs edges; no counts invented.
- Desktop graph fits both 1440x900 and 1440x720, including selected details and legend. At 1440x900, page scrollHeight fell 1196 -> 888 px (clientHeight 888); canvas bottom 1080 -> 820 px.
- Cost diagnosis: no viewer reset reproduced. Production paid answer 246e071da8414601a1cf5826bf9358fd remains $0.0054 before/after calculation opening; df2d9d7bb9f24516afa1de33ff00749b is a DIFFERENT cached answer with real cost $0.0000. Added regression coverage for separate paid/cached answers, opening a drawing and refreshing the chat; no production cost logic changed.
- Checks: tsc PASS; Vitest 99 files / 571 tests passed, 9 existing skipped; Playwright 2 passed (11.6 s), via scripts/heavy.sh against local web + read-only prod API. Four real documents across CubiCasa5K, IFC bench and Swiss Dwellings; all costs unchanged. No live model calls/spend.
- Random unseen reserve selected before development, opened only in final validation: cubicasa5k__high-quality-108 (chat 56d4138a-315b-423a-bfe4-f7e9d393a157), PASS.
- Screenshots: [graph before](/Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/before-graph.png), [graph after](/Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/after-graph.png), [calculation before](/Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/before-calculation.png), [calculation after](/Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/after-calculation.png), [details](/Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/graph-details.png). Measurements and per-file costs: /Users/akshatthapa/Workspace/wt/uiglitch/results/final/UIGLITCH/report.json.
- Branch: final/uiglitch; last commit: b9fa2302c9b56c8b634c51d1c5a0910cdf62d552. Commits: 9ec4353, ff4d653, ec12863, 8026354, b9fa230. No node_modules or symlinks committed.
- CROSS-FILE: none (web/ and own results/final/UIGLITCH/ only; this handoff append explicitly requested).
- NEEDS-AWAIS: none.
- NEEDS: integrator merge final/uiglitch and deploy web.
