# BREAK-UI: click everything on the live web (Playwright, one browser)
Walk every screen and button: home, projects, upload, doc viewer (2D: zoom, pages, Views, highlight arrows, Clear highlights, markup/Tell Stoa tools, download), 3D (Visualise it, storeys, Walk, Edit, Findings, item click -> wall card, Overlay with...), chat (ask, Show thought process, How we know, Show calculation, Sources, citations 1..n, ... menu, Read aloud, Share, History, New, Pair a phone), side panels expand/collapse/resize.
Test viewports 1440x900, 1280x720, 1920x1080, 390x844 (phone), and with the right panel open (split view).
Look for: overlapping elements (captions over cards, text over buttons), clipped icons/text, horizontal scroll, buttons that do nothing, console errors (capture page.on('console') errors + failed network requests), wrong counters ("Highlight N of M" must match boxes drawn), dead links, stale states after switching docs/chats, slow loads (>5 s).
Screenshot every finding. Use docs: ifc_bench__ac20-arc, cubicasa5k__colorful-1732, cubicasa5k__colorful-12200, a swiss_dwellings doc.

BREAK-UI run started 2026-11-15 05:12 EET. Browser: headless Chromium + Metal, one browser; live https://stoa-pro.vercel.app. Evidence directory: /Users/akshatthapa/Workspace/wt/break/ui/evidence. Only this handoff is being appended; no app fixes or commits.

FINDING 1 [P1] Count evidence prominently claims zero margin while the same card says the margin is unknown
- Repro: doc cubicasa5k__colorful-1732; chat 5d66105f-15c1-4d03-9ee7-1c1cd79af67a; ask exactly "How many windows and doors are there?".
- Expected vs got: answer "There are 2 windows and 3 doors on this floor plan." How we know leads with "Margin ± 0" and "Margin: ± 0 elements", but then says for both window and door "Margin not known — Detector precision and recall have not been measured for this model and drawing source." The primary zero-margin badge contradicts the supporting uncertainty; judges can read this as exact accuracy despite five estimated elements.
- Evidence: /Users/akshatthapa/Workspace/wt/break/ui/evidence/03-cubi-count-wait.png (full answer).
- Suspected area: web/src/components/evidence-card.tsx and engine multi-kind reasoning/margin aggregation.

FINDING 2 [P1] Clear highlights leaves citation proof invisible, including after closing/reopening and reload
- Repro: doc cubicasa5k__colorful-1732; chat 5d66105f-15c1-4d03-9ee7-1c1cd79af67a; ask "How many windows and doors are there?"; open citation 1 (five boxes appear), click Clear highlights, click citation 2 or 1 again. Close viewer, click citation 1 again. Reload and reopen citation 1.
- Expected vs got: an explicit citation click should reveal its evidence again or offer a Restore highlights control. Got 0 numbered .evidence-region elements throughout; the Highlight N of 5 navigation and legend disappear, while the answer still promises "each with a numbered box". Reload/reopen did not recover the proof.
- Evidence: /Users/akshatthapa/Workspace/wt/break/ui/evidence/05-cubi-loaded-split.png (before, five boxes), 10-citation-after-clear.png and 11-reloaded-citation-boxes.png (after, zero boxes).
- Suspected area: web/src/viewer3d/useDrawingHighlights.ts and document-viewer.tsx; cleared scene state overrides explicit citation open.
