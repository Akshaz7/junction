# BREAK-COST: cost, speed and robustness (API only)
- Cost: for 30 varied questions record answer.cost.usd_total and latency; flag any answer > $0.05 or > 20 s, and any code-only answer (count/area on plan map/IFC) that calls a model at all.
- Repeat the same question twice: same answer and same value? (determinism)
- Concurrency: 5 parallel questions on different docs: any 500s/timeouts? (stay under the rate limit overall)
- Bad input: empty question, 5,000-char question, emoji, SQL/HTML injection strings, unknown doc id, chat with no docs, very long chat (15 follow-ups): graceful?
- WebSocket /ws live updates: does a message stream or does the client fall back cleanly?
Summarise p50/p95 latency and cost in your RESULT.

FINDING 1 [P1] Code-only IFC counts invoke a paid answer-writing model
- Repro: doc `ifc_bench__ac20-arc`; chat `c615211a-c47c-4c18-93b0-5b52b96760f1`; ask exactly `How many windows are in this model?` via POST /api/chats/{id}/messages.
- Expected vs got: CONTRACT 5.7 says numeric answers use templates with no model call. Got `**206 windows** in the selected model. [1][2][3][4]`, route `index`, cost.usd_total `0.009644`, calls `[{'task':'write_answer','provider':'runware_claude','model':'claude-sonnet-5-5','cost_usd':0.009644}]`; client latency 9.549 s.
- Evidence: `/Users/akshatthapa/Workspace/wt/break/cost/requests.jsonl` (question and complete SSE/answer), `answers.jsonl` label `baseline-ifc-1`.
- Suspected area: engine answer-writing/postprocessing after index solver; numeric template bypass.


FINDING 2 [P1] Ordinary raster count exceeds the 20-second latency budget
- Repro: doc `cubicasa5k__colorful-11397`; chat `615be178-5cd0-425e-bb24-007a5d1ec5f4`; exact question `How many windows are shown?`.
- Expected vs got: finish within 20 s; client measured 20.867 s for `**There are 11 windows on this floor plan.** [1]`, cost $0.005386 (vision recount $0.002606 + answer writing $0.002780). HTTP 200; no crash.
- Evidence: `/Users/akshatthapa/Workspace/wt/break/cost/requests.jsonl`, label `baseline-raster-1` in `answers.jsonl`. Later slow cases will be consolidated below.
- Suspected area: vision recount + engine/explain.py answer-writing latency on the synchronous answer path.


PASS WebSocket/SSE: `/ws?chat_id=3b…` actual id in `ws-evidence.json` opens in 0.436 s after chat creation; ping→pong works. `chat.message` user, `chat.status`, `chat.delta`, and `chat.message` assistant arrive. SSE answer completes in 2.982 s; GET chat has 2 saved messages. API-only test; browser reconnect fallback not exercised. Evidence: `/Users/akshatthapa/Workspace/wt/break/cost/ws-evidence.json`.


RUN CONTEXT 05:15 EET: live backend changed during probing: initial health build `b55d136` (image built 02:46:43Z), then health at 03:15:43Z reports `188c9e7` (image built 03:11:22Z, uptime 164 s). Results may span a deployment. WebSocket test chat id is `ac2d6c96-7624-4c04-a6d4-c3ae231d2ad9` (full canonical id replacing the abbreviated PASS note).

FINDING 2 additional repro: doc `uploads__city-house-munich-arc-fc831c34795d`, chat `70359aa0-42a1-43c4-bc77-e6ee348bfac5`, exact question `How many doors are there?` → `**16 doors** in the selected model. [1][2][3][4][5]`, 54.092 s client latency. This is an IFC index count, not first-time raster detection. Full SSE timings in requests.jsonl, baseline-large_ifc-2 in answers.jsonl.
FINDING 1 suspected area confirmed by read-only inspection: `engine/explain.py:explain` calls `write_answer` for index/planmap code answers. Its `future.result(timeout=12)` is inside `with ThreadPoolExecutor(1)`, whose exit joins the worker before returning, so the nominal 12-second timeout does not bound end-to-end latency. No code changed.


PASS concurrency: five questions started together on five different documents (AC20 IFC, City House IFC, Swiss DXF, CubiCasa raster, uploaded FZK PDF), exact question `How many walls are there?`. All 5 returned HTTP 200 with a saved final answer; no SSE errors, 500s or timeouts. Client latencies: 3.837s, 7.376s, 2.675s, 7.332s, 4.410s. Evidence: `/Users/akshatthapa/Workspace/wt/break/cost/concurrency-results.json`; chat ids in `parallel-chats.json`.


PASS bad inputs so far: empty/whitespace → clear zero-cost abstention; emoji → examples of supported questions; SQL string → abstention; unknown doc in chat creation and message selection → HTTP 404; no selected docs → asks which drawing. 5,000-character question was accepted and answered but took 51.772 s (FINDING 2). Exact requests/responses are in requests.jsonl. HTML and 8,001-character upper-bound checks still running/completing.

FINDING 3 [P0] HTML text before a valid count question silently changes 206 windows to zero
- Repro: doc `ifc_bench__ac20-arc`; chat `0443b7ac-b4db-4784-9552-d5b022b61469`; POST /api/chats/{id}/messages with exact content `<script>alert("break-cost")</script> How many windows are there?` (no doc_ids override; chat is attached to AC20).
- Expected vs got: handle the HTML text gracefully (reject it or answer the actual window-count question). Plain question `How many windows are in this model?` returns 206 on the same doc. HTML-prefixed question returns value 0, abstained false, confidence 0.5: `**I found no windows in this model.** I searched 784 modelled elements (column, door, furniture, railing, room, site, slab, stairs, wall, window); a zero here means none of those is a window, not that the building has none, since it may not be modelled or drawn. [1]`.
- Evidence: `/Users/akshatthapa/Workspace/wt/break/cost/html-failure.json` (complete request, trace and answer); `answers.jsonl` label `bad-html`; plain control `baseline-ifc-1`.
- Suspected area: question parser/filter extraction treats markup or injected alert text as an IFC scope/filter. Isolated controls pending.


FINDING 3 root-cause evidence: the same failed answer trace explicitly says `206 window elements of 784 in the model`, followed by `label ['break-cost']: 0 matched`, then `0 window`. The HTML alert payload was interpreted as a label filter; the source data itself contains all 206 windows.
