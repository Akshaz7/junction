# JUDGE-SCALE: you are obsessed with scale and units.
Bring: an imperial (feet/inches) US floor plan PDF or image, a 1:50 and a 1:200 metric plan, a plan with a scale bar but no ratio, an image with no scale at all. Ask areas and lengths in m² and ft², 'what scale is this drawing', door widths. Check: does it detect the scale correctly, say where the scale came from, label estimates, and convert units right? Measure ground truth yourself from printed dimensions.

---
LIVE AUDIT START 2026-11-15 03:18 UTC (05:18 Helsinki); deadline 03:58 UTC.
Workspace evidence: /Users/akshatthapa/Workspace/wt/judge/scale/.
Public source 1: https://www.mass.gov/doc/3560modular-passive-adu-for-ma/download
Uploaded through Playwright file chooser as judge-scale-imperial-adu.pdf (5,501,973 bytes, 10 pages), upload id uploads__judge-scale-imperial-adu-e97ff63c6980. No team data or refs used.
Ground truth independently read from rendered PDF page 4: FLOOR PLAN SCALE 1/4 inch = 1 foot = 1:48. Bedroom 1 12 ft x 11 ft = 132 ft² = 12.26320128 m²; Bedroom 2 nominal dimension rectangle 12 ft x 8 ft 8 in = 104 ft² = 9.66191616 m² (shape/closet inclusion must be stated); living dimension rectangle 16 ft x 11 ft = 176 ft² = 16.35093504 m². Overall top width 41 ft 8 in = 12.7 m. Source cover reports gross area 894 ft² = 83.05531776 m². Source plan screenshot assets/imperial-page4.png.
Public source 2 downloaded: https://docs.planning.org.uk/20250205/145/SR5FNQQCHDS00/av2x5pybj3311ikh.pdf (metric 1:50 ground floor, multiple unrelated scale bars; not yet uploaded).

FINDING 1 [P0] Upload loses its processing status after a successful transfer
- Repro: mass.gov public PDF above; Chat > Upload a drawing > Choose file > judge-scale-imperial-adu.pdf. Upload returned 200 at 03:21:15 UTC; ingest POST returned 200 at 03:21:24; later status request returned 302 at 03:21:57.
- Expected vs got: expected ready drawing or a usable processing state. Got "Could not confirm processing" / "Could not check processing progress. Check your connection and try again." after a 5.2 MiB upload. The app blames my connection without showing the backend failure. Investigating whether Data can recover it; no answer correctness claim yet.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/scale/screenshots/04-imperial-status.png

UPDATE FINDING 1 at 03:24 UTC: Data did not list the upload until a full browser reload. After reload it lists a 10-page PDF as "1 page"; the image and scene requests both return 404. Ask about it creates chat 1e5f48b8-fce3-4120-adc8-221396321f5c and answers the exact question "judge-scale-imperial: On PDF page 4, what scale is the floor plan? Give the exact printed scale and its unitless ratio, and the Bedroom 1 area in ft² and m² using its printed dimensions. State the source page and show the calculation." with "This document has no readable drawing data on this server (no plan map, model or text), so I cannot answer questions about it." Cost $0.0000. Honest refusal is good; the core upload-to-answer flow still failed. Screenshots: screenshots/07-imperial-viewer.png, screenshots/08-imperial-first-answer.png, screenshots/09-imperial-no-data-proof.png.

FINDING 2 [P1] Data silently goes stale and conceals my new upload
- Repro: after first upload's progress failure, close dialog > Data > search "judge-scale". No match. Reload browser with same query and the file appears.
- Expected vs got: expected immediate access to my upload after the app says "Find it in Data". Got "No documents match" until reload. This is a trap for anyone following the app's recovery instruction.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/scale/screenshots/06-search-upload.png

Public source 3: https://docs.planning.org.uk/20251121/83/T2DHXQEPH0O00/umfvyjid80ob7bh0.pdf
Second UI upload at 03:24 UTC: judge-scale-metric-pack.pdf (3 pages, ~0.8 MiB) combines unchanged source-2 sheet (ground floor 1:50, figured 12000 mm overall width, D01 and D02 leaf annotations (838) mm) and unchanged source-3 sheet (floor plan 1:50, site plan 1:200, location plan 1:1250, all on same A1 sheet). Page 3 is a judge-prepared crop of source-3 floor plan with a labeled 0–5m graphic bar and no ratio. Note: page-3 bar and plan were fitted separately; do NOT use that page for a numerical length truth claim. It can test whether the model recognizes graphic calibration rather than inventing a ratio. assets/prepare-fixtures.py documents the fixture construction. Third planned upload is the source-3 floor-plan PNG crop with all scales and dimension cues omitted; correct behavior is to decline real-world areas/widths pending calibration.
UPDATE FINDING 1 03:25 UTC: direct read-only API status confirms {"status":"none","step":"none","progress":0,"stages":[],"detail":"no ingestion has run for this document"} for imperial upload. Evidence saved assets/imperial-ingest-status.json. Metadata survived; usable drawing data did not.

PROGRESS 03:26 UTC: 8 minutes in. Two public fixture uploads made through live UI, one at a time. Imperial upload is unusable; honest $0 refusal logged. Metric mixed-scale pack processing. Testing phone pairing, compare, changes and tool surfaces while it works. The UI itself polls ingestion roughly every 1.6s; closed the dialog to keep shared backend load down. No app code touched.

Metric ingest read-only status at ~03:27 UTC: {"status":"running","stages":[],"detail":"queued","step":"queued","progress":0.0,"started_at":1794713116.3698509}. Keeping uploads sequential: third PNG not uploaded while this job is running. Source dimensions checked: page 1 overall 12000 mm = 12 m = 39.37007874 ft; D01/D02 (838) = 0.838 m = 32.99212598 in = 2.749343832 ft. A sheet-wide 1:200 assumption would inflate 1:50 lengths 4x and areas 16x.

FINDING 3 [P0] Pair-a-phone silently hijacks this judge's active chat with another judge's work
- Repro: from my blank/new chat, click Pair a phone. Button immediately says "Paired" before any phone is scanned. Navigate Data while metric upload runs, then Chat; reopen Pair a phone and Unpair.
- Expected vs got: expected my own chat/selection to stay put. Got another worker's active thread starting "judge-tech-raster: How many bedrooms are shown on this floor plan?", including their later live questions and their selected judge-tech-raster document. I never selected that chat or file. The network started pairing many unrelated chat IDs while I was on Data. This is a shared-workspace event-scope failure, not an accuracy test of the other worker's file. Unpaired promptly to stop the cross-talk.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/scale/screenshots/13-chat-hijacked-after-pairing.png (and screenshots/11-pair-phone.png for premature "Paired" state).

UPDATE FINDING 1 03:27 UTC: second upload, metric pack uploads__judge-scale-metric-pack-dce9e161a8d5, repeated the same data-loss pattern: 200 upload, multiple successful running/queued status responses, then direct status became "none" / "no ingestion has run for this document" within ~2.5 minutes. Evidence assets/metric-ingest-status.json and assets/metric-ingest-status-2.json. Two independent public PDFs now affected; not just a difficult first source.

Third and final upload through UI file chooser at 03:27:41 UTC: judge-scale-unscaled.png, 82,175 bytes, upload id uploads__judge-scale-unscaled-f9461ab99e13. Derived from public source-3 PDF by a floor-plan-only crop: no dimensions, no ratio, no scale bar. It reached "Ready" in ~20 seconds, unlike the two PDFs; the dialog simultaneously says "Still processing 3D…" for this 2D image (screenshot screenshots/16-unscaled-processing.png). Browser-side status requests throttled to one per 12 seconds to respect shared backend rate; no application code changed.
