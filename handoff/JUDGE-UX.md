# JUDGE-UX: you are the founder who owns product and design. First-time user, no instructions.
Download 2 files of your choice (one floor-plan image, one IFC). Starting at the home page with no help: can you figure out how to upload, ask, see the proof, go to 3D, try AR (Pair a phone), share an answer, find history, use Tell Stoa (teach a symbol), use projects? Time each task. Test at 1440x900, 1280x720 and phone 390x844, and with the side panel open (split view).
Shit-talk everything: jargon (IDs, GUIDs, raw IFC names), wordy panels, overlapping/clipped elements, confusing counters, dead buttons, slow spinners, console errors (capture page.on('console') + failed requests), inconsistent design versus a polished Stoa-like product.

## Live UX audit — 2026-11-15, started 03:18 UTC (05:18 Helsinki)
Report only. Evidence root: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/. One headless Chromium; console, page errors, failed requests and API responses recorded. Initial viewport 1440x900. No source implementation inspected.
Public inputs selected independently:
- judge-ux-bequet-ribault.png — https://upload.wikimedia.org/wikipedia/commons/f/fb/Drawing_of_the_1938_Floor_Plan_of_the_Bequet-Ribault_House_in_Ste_Genevieve_MO.png (NPS/HABS 1938 measured plan, public domain; 3500x2914, 856 KB).
- judge-ux-clinic.ifc — https://media.githubusercontent.com/media/buildingsmart-community/Community-Sample-Test-Files/main/IFC%202.3.0.1%20%28IFC%202x3%29/Medical-Dental%20Clinic/Clinic_Architectural.ifc (buildingSMART community public sample; download in progress).

FINDING 1 [P1] “Paired” is a lie before any phone connects
- Repro: fresh Chromium session, home → Pair a phone (03:21 UTC); no phone scanned anything. UI immediately changes the button to “Paired” and offers “Unpair.”
- Expected vs got: “Waiting for phone” until a second device connects. Got “Paired” simply for generating a QR code. This is a QR-link generator pretending it has confirmed a device connection.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/07-pair-phone-open.png

FINDING 2 [P1] Unprocessed IFC gets a “Verified” badge and a clean bill of health
- Repro: Projects → New project → name judge-ux-clinic-project → Upload files → judge-ux-clinic.ifc → Create with 1 file → Overview. Project db340a33-e6bd-4bf7-9953-561ae91d6dbd; doc uploads__judge-ux-clinic-7c3a6e3ccc41.
- Expected vs got: Pending analysis, with checks unavailable. Got all totals “–”, “No levels could be told apart yet. Set a level on a file in Files”, coverage “Model · still being read” beside “Verified”, and “Nothing flagged in these files.” The app has not read the file and already reassures me it is verified. The level instruction blames my metadata while its own parser is still waiting.
- Ground truth: independently counted IFC STEP entity declarations: 254 IFCDOOR, 58 IFCWINDOW, 269 IFCSPACE, 4 IFCBUILDINGSTOREY. File 13,003,205 bytes, SHA256 2ac970ce065ecac4e0c9e5f453a257169e90d0067f419b7e33533a64ef837880. Details in evidence/ifc-ground-truth.txt.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/16-overview-unprocessed.png

FINDING 3 [P0] Live workspace falls into disabled “Local demo” after slow document load
- Repro: upload plan, navigate Data, reload, create judge-ux-clinic-project, open uploaded IFC → Ask about it. At 03:22–03:24 UTC header switches from Connected workspace/Connecting… to Local demo. Enter exact question: “judge-ux-clinic-count: How many doors and windows are in judge-ux-clinic.ifc? Show the source and highlight every counted door in 3D.”
- Expected vs got: ask a question about my successfully uploaded file, or a clear retry/reconnect control. Got “Offline sample content generated for demo” and disabled Send question despite typed text. The live /api/projects and file upload requests returned HTTP 200; this is not a wholly unreachable service. /api/docs requests aborted after ~30s and the UI strands the user in demo mode.
- Chat id: none could be created; project db340a33-e6bd-4bf7-9953-561ae91d6dbd.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/21-ifc-chat-state.png; /Users/akshatthapa/Workspace/wt/judge/ux/evidence/22-split-1280-offline.png
- Logs: evidence/failed-requests.jsonl. No uncaught page errors so far; two console 404 errors for the still unavailable IFC preview.
- Update to FINDING 3, 03:24 UTC: a full browser reload recovered Connected workspace and enabled chat. Recovery exists, but is undiscoverable in the disabled screen; the draft question was lost on reload.

FINDING 4 [P0] Phone split view buries chat with no visible way back
- Repro: project → Ask about it, Project content side panel open; resize from desktop to 390x844 (phone viewport). Project db340a33-e6bd-4bf7-9953-561ae91d6dbd.
- Expected vs got: a dismissible drawer or a panel that stacks without hiding the task. Got an entire screen of Project content, a mostly blank IFC tile, and bottom nav. Chat, input, header actions and the panel toggle are covered; no close/back control is visible. Bottom nav still says Chat while I cannot see a chat.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/24-phone-project-chat.png

PROGRESS 03:25 UTC (~7 minutes): Both public files submitted through UI. IFC project created. Recovered from Local demo with reload. First compound count abstained honestly; a separate door count eventually returned the correct independently checked 254. Share copied a link and a fresh browser context opened the conversation. Phone with side panel open is unusable. Continuing proof, 3D, AR, history, teaching and image recovery.

FINDING 5 [P1] Simple IFC count costs money, takes ~50s, and wraps correct math in contradictory proof jargon
- Repro: chat 2ca7eb58-e0b1-4f61-a79c-aa153f3b3ee1, question “judge-ux-doors: How many doors are in this IFC model?” submitted ~03:24:26, final visible ~03:25:18. File judge-ux-clinic.ifc, source URL above.
- Expected vs got: fast deterministic count, zero inference cost, a clear source check. Correct “There are 254 doors in this model.” matches direct IFCDOOR count, but costs “$0.0047”. Proof says “Found 254 doors marked on the drawing, each with a numbered box”, “Margin ± 0 (± 0%)”, and “Estimate · 100%” alongside “The source or calculation has not been independently verified.” A busy judge sees certainty, zero margin and non-verification all at once. Sources exposes raw uploads__judge-ux-clinic-7c3a6e3ccc41.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/32-door-answer.png
- Positive evidence for FINDING 5: Visualise it did open a real 3D scene with orange door geometry and “Doors 254”. That is useful and demonstrable, though the app autoplays a 14-step build-up and initially selects “TOF Footing” while showing doors spanning levels. Screenshot evidence/33-visualise-doors.png. The original compound door+window+3D request abstained; the simpler door-only request worked.

FINDING 6 [P0] Desktop viewer close button is covered by the project header
- Repro: project chat 2ca7eb58-e0b1-4f61-a79c-aa153f3b3ee1 → successful door answer → Visualise it → close Project content side panel → Show calculation → viewport 1440x900 → click Close drawing viewer.
- Expected vs got: close the drawing. Playwright's real pointer click repeatedly fails because the Project content button in the project pagebar intercepts pointer events over Close drawing viewer. The drawing header is visibly clipped under the fixed chat header; this is actual hit-target overlap, not just typography.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/38-close-viewer-blocked-1440.png. Pointer-interception trace captured in the audit tool output.
- Related proof crowding: Show calculation at 1280x720 shrinks the drawing to an absurdly narrow strip with two orange boxes and “Doors 2”, beside a calculation of 254. Technically per-page highlights, but no explanatory count scope. Screenshot evidence/36-calculation.png.
- Evidence correction for FINDING 6, 03:27 UTC: the attempted 38-close-viewer-blocked-1440.png capture timed out; it is NOT an existing screenshot. Existing screenshot evidence/36-calculation.png shows the clipped header at 1280. After resize to 1440, the main tab stopped responding even to body.innerText and screenshots (12s and 5s timeouts). A separate fresh-context share tab in the same browser still responds, so this is tab-specific rather than the entire browser being dead. No code changed; restarting only my browser session to continue the audit.

PROGRESS 03:28 UTC (10 minutes): Six findings logged, including disabled live chat, false verification before processing, phone panel obstruction, contradictory count proof/cost, and a desktop close-button collision followed by an unresponsive tab. IFC count 254 confirmed; orange 3D highlights work. Share opened the chat in a new context. Browser restarted after tab-level timeouts; continuing with Data, history, teaching and phone pairing. Network also recorded three HTTP 429 responses at 03:26:47–48 during shared-IP load; these are environmental concurrency observations, not yet attributed to one feature.

FINDING 7 [P0] Public floor-plan upload lands in Data but never becomes answerable
- Repro: uploaded judge-ux-bequet-ribault.png via home paperclip → Choose file at 03:20:35 UTC; reached 100%, then “Processing your drawing… Preparing your drawing…” and closed dialog as explicitly permitted. At 03:28 Data search judge-ux finds the 1-page PNG; open → Ask about it → “judge-ux-bedrooms: How many bedrooms are labelled on this floor plan? Show me exactly where they are.” Chat 75853acd-0610-4a73-84d3-5558b406ba36; doc uploads__judge-ux-bequet-ribault-83d2627806dc.
- Expected vs got: two bedrooms, visibly labelled BED ROOM in the downloaded original (upper left and lower right). Got “This document has no readable drawing data on this server (no plan map, model or text), so I cannot answer questions about it.” The answer is honest; the upload flow still failed. Over eight minutes later the file is presented as a normal document with no failure/retry status. Read-only status check says status “none”, detail “no ingestion has run for this document”, after the earlier UI status had said running/queued.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/03-image-upload.png; evidence/05-image-result.png; evidence/42-own-files-search.png; evidence/44-plan-question.png. Public download URL and original image path at start of report.

FINDING 8 [P1] Phone pairing works, AR silently disappears for my IFC
- Repro: desktop Pair a phone → copy displayed browser link into a separate iPhone-sized browser context (390x844, mobile/touch, iPhone Safari user agent; still Chromium emulation, not physical Safari) → existing chat arrives → Visualise it. File judge-ux-clinic.ifc; chat 2ca7eb58-e0b1-4f61-a79c-aa153f3b3ee1.
- Expected vs got: clear AR launch or a clear conversion failure with recovery. Browser pairing and 3D do work; no AR control or reason is visible. Read-only ingestion status reports usdz stage failed: “The 3D converter stopped before completing; it may have reached the server memory limit.” The viewer does not surface this failure. Cannot verify actual camera/world placement in headless emulation; no claim that device AR itself was tested.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/52-phone-pair-landing.png; evidence/53-phone-paired-answer.png; evidence/56-phone-3d-settled.png. Status evidence/uploads__judge-ux-clinic-7c3a6e3ccc41-status.json.

FINDING 9 [P1] “Tell Stoa” is buried behind an unlabeled marker metaphor
- Repro: spent roughly four minutes checking Add to question, Tools, Library, navigation More, answer More actions, right-click on drawing, then Place a note pin. Finally Highlight marker → drag over an item reveals “Tell Stoa” and “Mark this as…”. This was discovered only after a note panel said “Use Mark”; no visible toolbar control is named Mark or Tell Stoa.
- Expected vs got: a visible Teach a symbol / Tell Stoa entry on the drawing. Got a highlighter icon whose accessible name is “Highlight marker”, which sounds like markup rather than teaching the AI. The task succeeds once discovered: labelled an existing highlighted door “door”, pressed Enter, server saved a confirmed symbol (201), and panel shows “1 Door”.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/47-add-menu.png; evidence/61-mark-symbol.png; evidence/62-teach-mark-dialog.png; evidence/64-teach-saved-confirmed.png.
- Saved symbol id 0780fcfb-c96a-4463-bb70-920d9cc70c46 on my uploaded doc uploads__judge-ux-clinic-7c3a6e3ccc41, page 1. No team source files changed.

FINDING 10 [P0] Teach an already detected door and the app confidently double-counts it
- Repro: on my IFC's page 1, two doors are already orange/numbered. Highlight marker → drag a box around the first highlighted door → label “door” → Enter. Then in chat 2ca7eb58-e0b1-4f61-a79c-aa153f3b3ee1 ask “judge-ux-after-teach: How many doors are in this IFC model? Explain how my saved door mark affects the total.”
- Expected vs got: relabel/confirm the same existing door and retain 254, or warn that this overlaps a detected door before adding quantity. Got “There are 255 doors in this model.” “254 were detected in the model; 1 was added by your saved mark.” “Your \"door\" mark adds 1 to the total; without it the count would be 254.” It transparently describes its bad arithmetic, but it is still wrong: I did not add a physical door. UI still shows “Estimate · 100%”, “± 0”, “0 estimated”. Cost $0.0055.
- Independent check: original IFC unchanged, exactly 254 IFCDOOR records. Taught box [25.6491,21.9154,269.5660,73.5475] fully contains existing door box [40,40,256.2,43.7] for source item 2NHD_$8fb3ZexljM$wSStT. Their own answer evidence includes both as distinct items, proving the duplicate. Answer ee894c4290aa4bfa92912fb3a5bfa2c5; server latency 9.208s.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/62-teach-mark-dialog.png; evidence/64-teach-saved-confirmed.png; evidence/66-after-teach-answer.png. Full answer JSON evidence/answer-ee894c4290aa4bfa92912fb3a5bfa2c5.json.
- Update to FINDING 6: reproduced at 1440x900 without resizing the second browser. Clicking 3D is ALSO intercepted by .pj-pagebar-right. Successfully captured /Users/akshatthapa/Workspace/wt/judge/ux/evidence/68-viewer-header-collision-1440.png. Measured pagebar right rectangle x529.6–1410, y22–54; Close drawing viewer x1369–1401, y37–69: 17px vertical overlap. This confirms the desktop header collision independently of the earlier unresponsive tab.
- Update to FINDING 10: project Overview also reports 255 doors and adds “No level in the model: 1 door” for the taught duplicate. Storeys 4, rooms 269 and windows 58 match independently counted IFC entity declarations. Screenshot evidence/73-project-overview-final.png. Teaching pollutes project totals, not only one chat response.
- Positive creativity check: project Graph renders a real item/relationship graph (3,224 items, 15,636 links, seven open issues), searchable by rooms/doors/systems. Overview surfaces concrete source-data quality checks with Show links. Screenshot evidence/72-project-graph-ready.png. The “50 Check these” graph counter is unexplained beside seven open issues.
- Timing refinement for FINDING 5: restored chat payload records server latency 14.328s and exactly $0.004706 (one write_answer model call) for the simple 254-door answer. The earlier ~50s figure was sampled audit wall-clock including inspection, not measured inference latency; use 14.328s as the defensible server timing. The compound abstention records 744ms/$0.
- Retrying the identical NPS PNG through the UI as judge-ux-bequet-retry.png at 03:34:47. This time the dialog reaches “Reading drawing · 0%”. Original file still says Page preview unavailable. No code or pipeline manually changed.

PROGRESS 03:38 UTC (20 minutes): Ten findings logged. Fatal accuracy repro: a saved mark fully overlapping an existing IFC door changes 254 → 255 in chat and project totals. Retrying the original floor plan as a fresh UI upload; it remained queued/0% for the observed first 40 seconds. Phone pairing and 3D were exercised; physical camera AR is outside headless emulation and the app's AR converter failed for this IFC anyway. Finishing 3D edits, comparisons and advisor before final scorecard. No application code edits or commits.

FINDING 11 [P1] 3D edit selection uses raw GUIDs and gives no dimensional review before save
- Repro: open own chat via shared/standalone route (avoids project-header collision) → Visualise it → Edit → click geometry → Move → drag 20px right → Save as new version. Selected wall 3LbNSBzHHBSuzhUUvuwAbw.
- Expected vs got: readable “Wall — Second Floor”, a visible displacement in metres and a clear before/after confirmation. Got “Selected: 3LbNSBzHHBSuzhUUvuwAbw” with another GUID label over the model, and drag instructions “Snaps to 0.1 m.” After drag, no displacement is displayed in the edit bar; it only says “No advice for this change.” Saved “Edited version 1 (1 moved)” successfully. I cannot review how far I moved the wall before saving from this UI.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/85-edit-selected-door.png (despite filename, selected a Wall); evidence/86-move-wall.png; evidence/87-wall-moved.png; evidence/88-save-edited-version.png.
- Positive: actual 3D edits and version save work on the independently supplied IFC. No application source code was changed.
- After saving the 3D version, my Chromium connection unexpectedly closed (browser.isConnected false, pageClosed true, zero contexts). Cannot attribute that event to application code versus shared-host/browser resources; do not treat it as a proven app crash. Restarted my browser to inspect the saved version through Compare. Existing screenshots and server save response remain.
- Positive follow-up to FINDING 11: Compare restored the saved version correctly and showed the wall move on a numbered before/after plan. Text finally quantifies “moved 1.8 m west, 5.4 m north”; a small screen drag made a multi-metre move that the edit view had not quantified. Side by side and Wipe work. Screenshots evidence/92-own-wall-compare-loaded.png and evidence/93-compare-wipe.png. Version persistence survived the browser disconnect.
- Additional navigation check: “Compare” and “Changes” are two different comparison entry points. Compare handles saved 3D versions; Changes handles two uploaded documents and a revision feed. Compared original/retry copies of my NPS plan through Changes: honest “Comparison unavailable — Page 1 has no plan map in one version; it was not compared.” No fabricated diff. Screenshot evidence/95-identical-plan-comparison.png.

FINDING 12 [P1] Advisor is a wall of rule IDs, repeated legal text and unexplained evidence caps
- Repro: Tools → Drawing judge-ux-clinic → Run checks → scroll to Advisor. No legal validity claim made here; this is a UX/verification finding.
- Expected vs got: readable issue titles, visible scope, expandable source quotations and a complete evidence count. Got top-level “fi-acc-door-clear-width” and “fi-fire-exit-width” identifiers, an English summary plus repeated English/Finnish source text, and “Check clear width of 138 doors on First Floor” with a “Show 50 items” button. The next 94-door card also says “Show 50 items”; the cap and remaining items are unexplained. Eight Suggestions plus a separate Advisor repeats issues in another format. One finding consumes over 300px vertically at 1440x900.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/ux/evidence/98-advisor-finished.png; evidence/99-advisor-bottom.png.
- Positive: actual source links, cautious “could be under” / “Please confirm”, and evidence actions exist. I did not audit the legal rules or certify their applicability.
- Important recovery update to FINDING 7, 03:43 UTC: the second upload of identical image bytes, judge-ux-bequet-retry.png, eventually became readable. Asked “judge-ux-retry-bedrooms: How many bedrooms are labelled on this floor plan? Show the evidence.” Chat 3686b944-f590-4ae9-992a-a4a81d47295e returned the correct “There are 2 bedrooms on this floor plan.” Source view FIRST FLOOR PLAN, two evidence boxes, Estimate 60%, server latency 6.602s, cost $0.003522. This saves accuracy credit; the original upload failure and missing recovery UX remain. Retry uploaded 03:34:47; usable answer confirmed 03:43:24 (8m37s audit wall-clock; exact readiness time was not continuously monitored). Screenshot evidence/102-retry-bedroom-answer.png.
- Final plan proof verified: evidence boxes 1 and 2 correctly enclose the upper-left and lower-right bedrooms. Screenshot evidence/105-plan-proof-wait.png (despite filename, fully loaded) and evidence/106-plan-proof-1280.png. Viewer explicitly shows “Read once: $0.0604 · 121s” for the retry's processing cost/time. This is good transparency, though buried in a small document subtitle; question cost is extra. Both local PNG uploads have identical SHA256 2edfaf5e504773a4613d6a046192e6ec22815106d0cd980e3e914404f3f70edc.

Task timing record (UTC; audit wall-clock includes looking at screenshots and tool round trips, not a controlled usability study):
| Task | Observed time / outcome |
|---|---|
| Find upload | Paperclip → dialog → Choose file; two clicks. First home capture 03:19:06, file submitted around 03:20:35; discovery timing includes browser-harness setup, so do not interpret the whole interval as user confusion. |
| Upload floor plan | Original submitted 03:20:35, still unanswerable 03:28:36 (>8 min). Retry 03:34:47 eventually worked; server reports 121s reading time. |
| Create project + IFC | New project dialog 03:22:00, file chosen 03:22:11, project created 03:22:17; quantities/3D recorded ready by 03:23:42. |
| Ask | IFC simple count server 14.328s; raster bedroom count 6.602s; compound IFC request abstained in 744ms. |
| See proof | How we know appears with answer. First IFC answer captured 03:25:16; highlighted 3D 03:25:37; calculation inspected 03:26:13 (includes screenshots and resizing). Final raster citation clicked 03:43:36, complete evidence captured 03:44:06. |
| Pair phone | Pair popup 03:29:48; mobile link landing 03:29:58 (10s); existing answer captured 03:30:17; loaded phone 3D 03:30:37. |
| Share | Link copied 03:24:51; fresh-context landing 03:24:59 (8s); content subsequently loaded. |
| History | Open/loading 03:28:50; populated 03:28:57 (7s). Long shared list, no search. |
| Tell Stoa | First add-menu search 03:29:06; teaching input finally found 03:31:54 (2m48s). Label/Enter 03:32:05; saved mark verified 03:32:44. This measured interval supersedes the earlier rough “four minutes” estimate. |
| 3D edit + compare | Edit ready 03:37:30; selection 03:37:50; Move 03:38:08; saved version captured 03:39:01; restored comparison fully visible 03:40:44, including browser restart. |
| Advisor | Run checks 03:41:39; completed UI captured 03:41:58 (19s audit interval). |

Viewport coverage: 1440x900, 1280x720, 390x844; project content panel open, drawing split view, calculation panel, and phone full-screen drawing/3D. Physical iPhone camera placement remains unverified in headless Chromium.

Final AR check: the retry PNG's ingestion log reports a successful usdz stage, and its phone-sized 3D viewer honestly labels the model “3D approximated from the drawing”. In an iPhone Safari user-agent/touch Chromium context, I still found no visible AR launch link or button after the model loaded. This is a discoverability result for the web UI; physical Safari Quick Look/camera placement was not tested. Screenshot evidence/109-phone-raster-model-loaded.png. No claim that all AR generation fails: my IFC's conversion failed, my raster retry's conversion succeeded.

Audit limits and cleanup: all answers and uploads were exercised through the live UI. Read-only API status calls were used only to clarify the two initially pending uploads; other API evidence came from browser network listeners. Manual requests were sparse, but the app itself polled ingestion roughly every 1.6–2 seconds while the upload dialog was open, and pairing/background UI activity created additional requests; dialogs/phone context were closed to reduce shared-IP traffic. HTTP 429s occurred during the concurrent shared audit; no attribution to server capacity alone. Console records include four 404s, three 429s and four WebGL readback-stall warnings; no uncaught JavaScript page errors were recorded. The two browser restarts/disconnects are described above with attribution limits. All downloaded files, audit harness and screenshots stay uncommitted in this worker directory. My uploaded documents, taught duplicate and edited version remain available for reproducing findings.

SCORECARD

ACCURACY — 3/10
The original IFC door count (254), retry plan bedroom count (2), and project room/window/storey totals match my independent checks. Teaching a door already inside the app's own detection changes the answer and project total to 255 with a 100% score; that is a fatal take-off error.

VISUAL VERIFIABILITY — 4/10
Numbered bedroom boxes, orange 3D doors and numbered before/after wall edits are real and useful on my public files. “Verified” before reading, contradictory confidence/margin language, a buried source trail and covered viewer controls make the promise of checking every answer unreliable.

CREATIVITY — 8/10
The working relationship graph, phone pairing, symbol teaching, editable 3D, saved-version comparison and sourced advisor go well beyond a chat box. Several of the most interesting features are hard to discover, and teaching currently makes an already correct model count worse.

LOW INFERENCE COST — 6/10
The app exposes question costs and eventually showed the retry drawing's $0.0604 / 121s processing cost, which is good. A deterministic IFC door count still invokes a model to write the answer, costs $0.004706 and takes 14.328s server time; simple counts are not free.

Equal weighting: 52.5/100. I would not trust a quantity take-off from this build without independently recounting it.

TOP 5 FIXES

1. Deduplicate taught marks against existing source items before changing quantities. A fully overlapping confirmation must not create another physical door; offer confirm/relabel versus add, retain provenance, and keep chat/project/3D totals consistent. This fixes the most damaging demonstrated accuracy failure.
2. Make ingestion and connection states recoverable and persistent. Show queued/reading/ready/failed beside the file, preserve the actual failure, add retry/reconnect, retain drafts, and show AR conversion status. Stop presenting an unprocessed document as Verified or abandoning a live user in disabled Local demo.
3. Fix the panel and header layout at all three tested widths. The project panel needs a visible phone close/back control, viewer controls need independent hit targets below the pagebar, and drawing/calculation content needs usable space in split view. Reproduce with screenshot 68's measured overlap and screenshot 24's phone obstruction.
4. Rebuild the proof presentation around a readable source, scope and method. Separate measured quantities, user marks and estimates; drop uncalibrated percentages and misleading zero-error headlines; collapse long legal/source text; show complete evidence counts; name Tell Stoa directly in the toolbar. Replace raw upload IDs, GUID-only selection and rule IDs with useful labels, and show move distances before saving.
5. Answer indexed counts with a deterministic template and zero model calls. Show reading cost before/at upload, keep later question cost visible, and spend inference on requests that need it. Preserve the working numbered boxes, real 3D highlights and version comparison while reducing latency and UI polling load.

RESULT: done
Completed 2026-11-15 around 03:47 UTC, approximately 29 minutes from start, within the 40-minute box. Report-only; no application code fixes or commits.
