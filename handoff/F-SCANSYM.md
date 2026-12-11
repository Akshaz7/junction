# F-SCANSYM (Claude) — counting symbols on scanned/raster drawings using the drawing's own legend

Worktree: /Users/akshatthapa/Workspace/wt/scansym on branch final/scansym (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


Large-building sheets carry electrical, lighting, fire-safety, HVAC and plumbing symbols explained in a legend. Our detector only knows doors/windows/toilets/sinks/showers/bathtubs. NOT PDFs (Awais owns PDF); raster images (png/jpg scans) only — the same code will later be reused by Awais on rendered PDF pages, so expose `count_symbols(image_path, legend=None, target=None) -> {counts, boxes, legend_used}` cleanly.
Do:
1. Find the legend region (text like LEGEND / SYMBOLS / MERKINNÄT / Legende / keynotes) on the sheet (plan map text items + layout), crop each legend entry (symbol + label).
2. Count a symbol on the plan: template matching (multi-scale, rotations 0/90/180/270, normalized cross-correlation on binarized crops, NMS) as the free first pass; then Gemini (task via engine/models call(), budget-capped) only to verify uncertain candidates in tiles, never to invent counts. Each found symbol gets a numbered box.
3. Questions: "how many <legend label> are on this sheet", "count the light fittings / sockets / smoke detectors", "what symbols are in the legend". If no legend: say so, offer the detector-known kinds only.
4. Evidence: Found (N boxes), Checked (template pass and model check agree on N of M), confidence Estimate/Cross-checked honest.
Data: search data/ and artifacts/ for raster sheets with legends (opening_design rasters, habs, finna, wikimedia, any png/jpg with "legend" in plan-map text). Report precision/recall on at least 3 real sheets you hand-check (write results/final/SCANSYM/eval.json with the boxes and your manual count). If none of our raster sheets has a legend, render 2 real ones from our own non-PDF sources or state that clearly.
Owns: engine/symbols.py (new), engine/tests/test_symbols.py, hook in engine/answer.py (CROSS-FILE).

RESULT SCANSYM (23:26 Sat 14 Nov): PARTIAL
- Works: count_symbols(image_path, legend=None, target=None) -> {counts, boxes, legend_used, ...}; legend finder (OCR rows + shape, heading/spacing validation), multi-scale/4-rotation NCC + NMS, model verify via call() (task symbols_verify, never adds counts, strong hits sampled, escalates to all if the sample disagrees), numbered boxes + "Checked" step + Estimate/Cross-checked confidence, "no legend" reply, area swatches abstained. 16 unit tests pass (MODELS_FAKE=1).
- Hand-checked (results/final/SCANSYM/eval.json): sports title sheet "egress door" truth 7, counted 6, precision 6/6, recall 6/7, cost $0.025 live. HABS nd0004: 2 area-swatch entries abstained (0 counted, correct). A020 life-safety: legend is line styles, 0 counted (correct, but legend list includes bogus room-text entries). Only ONE sheet has true point-symbol counts; the other three are abstention checks, so P/R rests on 6 hits. Not 3 real point-symbol sheets.
- Unseen random file (seeded at run time from non-heldout artifacts): opening_design__vacation-rental-transfer-20170827-details-for-sheet-metal-meeting-13 (construction detail, viewed: no legend) -> "no legend found", correct.
- Known gaps: OCR glues words in labels ("EGRESSDOOR/BUILDINGEXITLOCATION"); untitled blocks can yield false legend entries (A020 left text); line-style symbols never counted; legend answer does not tag swatch entries as areas.
- Branch final/scansym, last commit afd48ac
- CROSS-FILE: engine/answer.py (hook before sheetqa fallback), engine/models/models.yaml (task symbols_verify), engine/reasoning.py (skip card rebuild for route "symbols")
- NEEDS-AWAIS: count_symbols can run on rendered PDF pages; pass legend from another page via legend=; PDF ingest untouched.
- NEEDS: none
