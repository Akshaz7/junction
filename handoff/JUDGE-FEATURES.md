# JUDGE-FEATURES: feature-coverage judge

Persona: a meticulous product judge who has read the pitch ("every answer shows proof; the same numbered items carry through 2D, 3D and AR") and wants to see EVERY feature work end to end on the live app (https://stoa-pro.vercel.app). You do not care about edge-case accuracy here; you care whether each feature exists, works, and is understandable.

Use one IFC (e.g. the AC20/FZK house or a Duplex from buildingSMART samples) and one 2D plan (PDF or PNG) that you download yourself. You may also use the demo documents already in the library.

Exercise each of these, and log PASS / FINDING for every one with a screenshot path:
1. Knowledge graph (Graph view): open it, check that nodes and edges make sense, click a node, follow it to the evidence or item, and check that counts agree with chat answers.
2. 2D proof: numbered boxes on the drawing, citations, the evidence card, "Show calculation".
3. 3D: Visualise, the same numbered items glowing, legend, storey selection, walk mode, build-up playback.
4. 3D edits: remove or hide an element, the advisor cards reacting, save a version, compare versions (side-by-side or swipe), restore or reset.
5. AR: the "Show on table" control, USDZ download, the phone pairing flow (the pairing code or QR appears; you cannot use a real phone, so say so).
6. Tell Stoa: teach a correction and check later answers use it.
7. Saved skills or question templates: save one and re-run it.
8. Projects: create one, add 2 files, use project chat across both.
9. Exports: CSV or table export from an answer.
10. Voice: the microphone button exists and what it does (no real mic, so just note the behaviour).
11. Run checks or Advisor findings on the Tools page.
12. Library/Data: search, history, share link.

Finish with a FEATURE TABLE (feature | works / partly / broken / missing | one line), then SCORECARD (the same 4 criteria), TOP 5 FIXES and RESULT.


## Live judging run — 2026-11-15, started 06:23 Europe/Helsinki
- One headless Chromium session; app API requests serialized at >=10 seconds apart (<=6/min); max two UI uploads. No source changes or commits.
- IFC source: https://media.githubusercontent.com/media/buildingsmart-community/Community-Sample-Test-Files/main/IFC%202.3.0.1%20(IFC%202x3)/Duplex%20Apartment/Duplex_A_20110907.ifc (2,380,763 bytes), saved as judge-features-duplex.ifc.
- 2D source: https://upload.wikimedia.org/wikipedia/commons/f/fb/Drawing_of_the_1938_Floor_Plan_of_the_Bequet-Ribault_House_in_Ste_Genevieve_MO.png (876,357 bytes), saved as judge-features-bequet.png. Public-domain HABS measured drawing, Frank R. Leslie, 1938, MO-1114.
- Evidence root: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/

PASS / LIMITATION — checklist 10 Voice
- Repro: Chat > microphone (Speak a question), no hardware mic granted.
- Got: "Allow microphone access" appears inline. Button exists and permission failure is understandable. Actual speech transcription cannot be judged without a mic.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/07-voice.png

PASS / LIMITATION — checklist 5 phone pairing
- Chat > Pair a phone produces QR and a pairing URL with code, plus "Waiting for phone…". Unpair works. No real phone is available; phone streaming/AR remains unverified.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/09-pairing-ready.png

PASS — checklist 12 Data search
- Data > Search documents > judge-features returns the uploaded judge-features-duplex IFC. Open enters its viewer.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/13-search-duplex.png
- Observation: "Server is busy, retrying… (2)" and "Loading folders…" coexist with usable search. Requests deliberately paced; do not attribute the retry toast conclusively to backend failure.

Testing note 06:28: browser context was reopened inside the same Chromium process to clear intercepted-request backlog. Only one headless browser process exists; one IFC upload performed so far. Busy/retry states before this point may be amplified by request pacing and will not be scored as confirmed backend failures.

PASS — IFC answer and calculation (checklist 2, IFC baseline)
- Chat 7cabda0f-7daa-46f7-a4be-30a7072c58ce; exact question: judge-features-count: How many doors and windows are in this IFC? Show numbered evidence and calculation, and visualise the doors in 3D.
- Exact answer: "There are 14 doors and 24 windows in this model." Matches independent STEP counts (14 IFCDOOR, 24 IFCWINDOW). How we know, 38 cited items, calculation panel and $0.0000 displayed.
- Screenshots: screenshots/22-ifc-answer.png, screenshots/23-ifc-calculation.png, screenshots/24-ifc-citation.png (under evidence root).

PROGRESS 06:31: IFC uploaded, counted correctly (14 doors/24 windows); evidence and calculation opened; 3D entered but pending scene requests under pacing. Phone QR verified, voice permission UI checked, Data search passed. Second and final upload (public HABS floor-plan PNG) now in progress.

FINDING 1 [P1] The 100% badge outruns its own caveat
- Repro: judge-features-duplex IFC, count question in chat 7cabda0f-7daa-46f7-a4be-30a7072c58ce.
- Expected: proof strength stated without implying measured answer accuracy. Got "Verified · 100%", followed by "The percentage is an uncalibrated route/model score, not measured answer accuracy." Counts are correct, but the large badge is much easier to notice than the disclaimer.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/22-ifc-answer.png

LIMITATION — 3D first attempt timed out after 60 seconds while scene requests were queued by mandatory <=7/min pacing. Do not score this as a demonstrated backend crash. Screenshot screenshots/38-current.png. Will retry.

PROGRESS 06:37: Two uploads complete at transport level; own IFC count and take-off table work. Share succeeds with clipboard permission. Remaining work continues with a rolling six-request/min limiter, prioritizing scene assets so throttled metadata does not consume the model timeout. No backend behavior is mocked.

PASS / PARTLY — checklist 3 3D
- Own Duplex IFC renders with orange doors, blue windows and matching Doors 14 / Windows 24 legend. Citation pin 1 and selected-item pin 5 are visible. Level 1 selection works; Walk mode and arrow movement exercised, Escape returns to orbit. Automatic build-up reaches step 14 of 14; replay controls disappear after manual storey/walk interaction, so manual replay is not yet verified.
- Screenshots screenshots/43-3d-after-assets.png, 44-storey-level1.png, 45-walk.png, 46-walk-moved.png, 49-element-selected.png.
PASS — checklist 9 export
- More answer actions > Export report > Calculation CSV downloaded downloads/judge-features-calculation-report.csv. Independently opened: item IDs, element labels, kinds, 1-per-element counts, source pages and bounding boxes are present. Screenshot screenshots/42-csv-request.png.
PASS — Share after clipboard permission: "Link copied"; screenshots/33-share-permitted.png.
CHECKLIST 4 in progress: Selected door 1hOSvn6df7F8_7GcBWlRGQ in 3D, Remove hides it; restore/undo/reset become available. Findings and Save as new version invoked; pending backend results. Screenshots 49-element-selected.png, 50-removed-advisor.png, 51-save-version.png.

FINDING 2 [P0] Advisor invents more remaining Level 1 exits than the IFC has doors
- Repro: own public Duplex IFC; chat 7cabda0f-7daa-46f7-a4be-30a7072c58ce > Visualise > Level 1 > Edit > select door GUID 1hOSvn6df7F8_7GcBWlRGQ > Remove.
- Got: "Exit door D3 changed on Level 1" and "D3 is an outer door of Level 1. Hiding it leaves 7 other exits counted there."
- Independent check: parsed IFCRELCONTAINEDINSPATIALSTRUCTURE references in original downloaded STEP file. Level 1 (#39) contains exactly 6 IFCDOOR objects (#6652, #6757, #8066, #8169, #21821, #21929). Level 2 (#43) contains 8. After removing one Level 1 door, at most 5 doors remain there; 7 other exits is impossible on this source. Confident safety-flavoured arithmetic is worse than silence.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/52-edit-advisor-results.png
PASS — checklist 4 save and compare
- Save as new version returns "Saved as Edited version 1 (1 removed)." Compare with the original opens compare page with exactly 1 removed door. Side by side, Wipe and Overlay controls exercised. Screenshots screenshots/53-compare-version.png, 54-compare-wipe.png, 55-compare-overlay.png.

PASS — checklist 4 reset and checklist 3 manual playback
- Compare > Show in 3D renders the one-door change. Replay invoked and advances build-up steps; Reset edits removes the Removed (1) entry and disables undo/reset. Screenshots screenshots/59-manual-replay.png and screenshots/60-reset-edits.png.

PASS — checklist 11 Tools checks completed: 8 rules, 240 items, 5 findings, 11 rules explicitly not checked. Screenshot screenshots/61-tools-results.png.
AR limitation from live Help: "Show on table requires the native iPhone app." Desktop phone pairing QR was exercised; native table placement cannot be exercised in this headless desktop. Help screenshot screenshots/65-help.png. No USDZ download control has appeared in desktop answer, 3D, or export controls so far.

PASS — checklist 7 saved skill and rerun
- Library > create judge-features-door-count; prompt "judge-features-skill: How many doors are in this drawing? Show the source evidence." > select own Duplex > Run skill. Answer: "There are 14 doors in this model." Cost $0.0000 and evidence shown. Run clicked again to verify reuse. Screenshots screenshots/66-skill-rerun.png and screenshots/69-skill-rerun-second.png.

PROGRESS 06:47: Own IFC count, proof/calculation, 3D colouring, walk, storeys, replay, edits, version save/compare/reset, CSV export, saved-skill rerun and Tools checks exercised with screenshots. Own two-file project created; cross-file chat failed to answer separate-file request. Graph and own 2D plan checks in progress. Two uploads total.
FINDING 3 [P1] Project chat ignores separate-file scope
- Project 621bb06b-da14-4813-bd4b-4bd9efe9780c, chat f3887cc3-ec14-4493-8613-74bff18dbbdf. Prompt: "judge-features-project: These are two unrelated buildings. For each file separately, how many doors and bedrooms are shown? Cite evidence from BOTH files and do not merge their counts."
- Got only "I cannot compute the total across all selected models because one has no matching count data." Expected independent per-file results and citations; even the available IFC count was omitted.
- Screenshot pending final capture of project answer; initial prompt screenshots/74-project-chat.png.

PASS — checklist 2 own 2D plan proof
- Chat 76f2b51e-2bd6-442d-9d53-ceec818c5f03; prompt "judge-features-plan: How many bedrooms are labelled on this plan? Show numbered boxes and source evidence."
- Exact answer: "There are 2 bedrooms on this floor plan." Independent inspection of downloaded HABS image confirms two BEDROOM labels. Citation opens numbered boxes 1 and 2 with Rooms 2 legend; How we know and Show calculation display 1+1=2 and acknowledge unknown detection error. Answer $0.0000; source extraction cost visible as "Read once: $0.0616 · 142s".
- Screenshots screenshots/86-plan-calculation.png and screenshots/91-plan-numbered-boxes.png.
PASS / IN PROGRESS — Graph opened: 377 items, 1410 links, 0 cross-file links (appropriate for unrelated files). Show all items, Building elements filter, search and node selection exercised. Screenshots screenshots/79-graph-ready.png, 85-graph-door-all.png and 87-graph-node.png.

PASS / PARTLY — checklist 6 conversational teaching accepted
- Prompt in chat 76f2b51e-2bd6-442d-9d53-ceec818c5f03: "judge-features-teach: Tell Stoa: In this drawing, the left bedroom should be called Bedroom West. Remember this correction for later questions."
- Exact response: "Noted — I will refer to the left room labeled BED ROOM as Bedroom West." It explicitly limits this to "this conversation". Follow-up sent to check reuse; no dedicated Tell Stoa control found in desktop UI.
- Screenshot screenshots/91-plan-numbered-boxes.png actually captures this teaching response (the live conversation advanced before capture). Correct original two-bedroom proof screenshot is screenshots/94-two-bedroom-proof.png.
Graph node details opened with source file/page, source method vlm and confidence 0.55; Show in drawing invoked.

FINDING 4 [P0] Accepted correction is forgotten on the very next turn
- Repro: own HABS plan, chat 76f2b51e-2bd6-442d-9d53-ceec818c5f03. Teach: "judge-features-teach: Tell Stoa: In this drawing, the left bedroom should be called Bedroom West. Remember this correction for later questions." It answered "Noted — I will refer to the left room labeled BED ROOM as Bedroom West" and "I will apply your name Bedroom West to this room in this conversation."
- Next question: "judge-features-teach-check: What is the name of the left bedroom in this drawing? Use the correction I taught you." Got "The left bedroom is labeled BED ROOM on the drawing" and "No previously taught correction is present in this conversation or visible on the drawing." The correction is literally the previous exchange. This breaks the requested teaching workflow and its own promise. Each of these two turns cost $0.0050.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/91-plan-numbered-boxes.png (acceptance), /Users/akshatthapa/Workspace/wt/judge/features/screenshots/96-teach-followup.png (failure).
- No dedicated Tell Stoa control was discoverable; correction tested through the live chat, which explicitly accepted it.

PASS — checklist 12 History
- Chat > History lists own judge-features-plan and judge-features-project chats. Reopened own project chat through its history link. Screenshots screenshots/99-history-ready.png and screenshots/101-project-answer-restored.png.
Evidence update for FINDING 3: project answer can be reproduced via History; screenshot screenshots/101-project-answer-restored.png (wait for restored answer).

FINDING 5 [P1] Graph search gives false negatives until all items are loaded
- Repro: project 621bb06b-da14-4813-bd4b-4bd9efe9780c > Graph > search "door", also select Building elements.
- Got "Nothing matches" while showing only an overview subset. Click Show all items, wait, repeat the identical search: Door results now appear. Expected global search or a clear "not loaded" explanation, not a false absence claim.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/82-graph-elements.png and /Users/akshatthapa/Workspace/wt/judge/features/screenshots/85-graph-door-all.png.
PASS — Graph node-to-evidence flow: Bedroom 1 / IfcSpace / A202 has source and a contained-in edge to own Duplex file. Show in drawing eventually opens its page 3 with a single highlight. Source panel initially says page 1, while the drawing resolver uses page 3; do not trust the raw page label without opening evidence. Final loaded drawing screenshot follows.
PROGRESS 06:53: All 12 checklist categories exercised or explicitly marked hardware/native limitations. Two confirmed P0s: wrong advisor exit count and correction forgotten next turn. Final evidence capture, report consolidation and browser shutdown remain.

PASS / PARTLY — checklist 1 Graph completed
- Graph nodes and edges include project > source files and file containment. Selected Bedroom 1 / IfcSpace / A202, followed Show in drawing to actual IFC page 3 with one numbered highlight; drawing labels A202 as 26.1 m², consistent with the chat take-off value 26.12 m² after rounding. Project summary counts (14 doors, 24 windows) agree with independently checked IFC chat. Source node page label says 1 although resolved drawing is page 3.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/106-graph-source-confirmed.png.
FINDING 3 final screenshot: /Users/akshatthapa/Workspace/wt/judge/features/screenshots/105-project-answer-confirmed.png shows the restored wrong-scope answer and both selected files.
Final test limitations: no real phone or mic; native Show on table and actual AR placement untested; no desktop USDZ download control found. Voice briefly showed Allow microphone access, then Listening despite no real audio input; transcription unverified. Source timeouts/retry banners caused or amplified by mandatory request pacing are excluded from defect counts. No 429 or 5xx responses were observed in recorded live responses.


## Final audit disposition
The final table below supersedes intermediate “in progress” notes. Exactly two UI uploads were used: the public 2.3 MB Duplex IFC and 0.8 MB HABS plan. One headless Chromium browser process was used, with tabs/contexts reused; it is now closed. No application code was fixed, edited or committed.
Request pacing began at one API request per ten seconds and later used a rolling six-request/minute queue. No responses were mocked. Timing failures caused or amplified by this pacing are excluded from confirmed defects. Native AR placement, USDZ download and real speech transcription remain unverified, not successful passes.
Finished 06:55:41 Europe/Helsinki, within the 35-minute limit. 100 screenshots captured. Network path/timestamp metadata: [network-metadata.json](/Users/akshatthapa/Workspace/wt/judge/features/network-metadata.json). CSV artifact: [judge-features-calculation-report.csv](/Users/akshatthapa/Workspace/wt/judge/features/downloads/judge-features-calculation-report.csv).

## FEATURE TABLE
| Feature | Status | One line / evidence |
|---|---|---|
| 1. Knowledge graph | partly | Nodes, edges and source jump work; A202 area agrees with chat after rounding. Search falsely misses unloaded items. [85-graph-door-all.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/85-graph-door-all.png), [106-graph-source-confirmed.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/106-graph-source-confirmed.png) |
| 2. 2D proof | works | Two real bedrooms boxed 1–2; citations, How we know and calculation work. [94-two-bedroom-proof.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/94-two-bedroom-proof.png), [86-plan-calculation.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/86-plan-calculation.png) |
| 3. 3D | works | Own IFC glows by category; 14/24 legend agrees; numbered selection, storeys, walk and playback exercised. [43-3d-after-assets.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/43-3d-after-assets.png), [49-element-selected.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/49-element-selected.png), [59-manual-replay.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/59-manual-replay.png) |
| 4. 3D edits / versions / advisor | partly | Remove, save, compare modes and reset work. Reactive advisor gives a wrong exit count (P0). [52-edit-advisor-results.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/52-edit-advisor-results.png), [55-compare-overlay.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/55-compare-overlay.png), [60-reset-edits.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/60-reset-edits.png) |
| 5. AR / USDZ / pairing | partly | QR and pairing link work. Show on table requires native iPhone app; no desktop USDZ control found. No real phone tested. [09-pairing-ready.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/09-pairing-ready.png), [65-help.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/65-help.png) |
| 6. Tell Stoa / corrections | broken | Chat accepts Bedroom West, then denies the correction exists on the very next turn; dedicated teaching control not found. [91-plan-numbered-boxes.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/91-plan-numbered-boxes.png), [96-teach-followup.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/96-teach-followup.png) |
| 7. Saved skills / templates | works | Created judge-features-door-count and ran it twice on own IFC; both return 14 doors with proof and $0.0000. [75-skill-rerun-result.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/75-skill-rerun-result.png) |
| 8. Projects / two-file chat | partly | Created project and added both uploads. Chat ignores separate-file scope and provides neither file’s result. [73-project-created.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/73-project-created.png), [105-project-answer-confirmed.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/105-project-answer-confirmed.png) |
| 9. Exports | works | Calculation CSV downloaded and independently opened; item IDs, kinds, counts, pages and source boxes are present. [42-csv-request.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/42-csv-request.png) |
| 10. Voice | partly | Mic button requests access, then shows Listening; no real mic, so transcription cannot be verified. [07-voice.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/07-voice.png) |
| 11. Tools / Run checks | works | Completed 8 rules on 240 items, 5 findings; 11 unavailable checks explicitly disclosed. Functional pass, not blanket accuracy validation. [61-tools-results.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/61-tools-results.png) |
| 12. Library / Data / history / share | works | Search finds own uploads; History reopens own chat; Share copies link after clipboard permission. [13-search-duplex.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/13-search-duplex.png), [99-history-ready.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/99-history-ready.png), [33-share-permitted.png](/Users/akshatthapa/Workspace/wt/judge/features/screenshots/33-share-permitted.png) |

## SCORECARD
**ACCURACY — 4/10 (25%).** The unseen-file basics were right: 14 doors, 24 windows and two bedrooms. The advisor’s remaining-exit count is wrong, and an accepted correction vanishes on the next turn.

**VISUAL VERIFIABILITY — 7/10 (25%).** Numbered 2D boxes, citations, calculations, CSV items and selected 3D highlights are actually inspectable. Graph search can falsely imply absence, and “Verified · 100%” overstates its own caveat.

**CREATIVITY — 8/10 (25%).** Storeys, walk mode, build-up, editing, saved versions, comparison and graph navigation are real product features. The teaching loop fails, and native AR could not be demonstrated in this web-only run.

**LOW INFERENCE COST — 9/10 (25%).** IFC counts, scan counts and the model-source take-off show $0.0000. The scan’s $0.0616 read-once cost and the two $0.0050 vision turns are also visible, so the cost story has concrete evidence.

**Weighted score: 7.0/10.** Broad demo, two serious reliability failures; I would not trust the advisor’s totals or its teaching promises.

## TOP 5 FIXES
1. **Fix advisor scope and exit arithmetic.** Count the actual storey’s source IDs after edits and show the exact surviving exit set; never substitute another floor’s count.
2. **Make accepted corrections persist into the next answer.** Either save and apply the correction or say it was not saved; do not promise memory and immediately deny the previous exchange.
3. **Respect per-file project questions.** Return available results for each source and explicit unknowns for the others, with citations, instead of refusing a total nobody requested.
4. **Search the entire graph or label the search scope.** “Nothing matches” must not mean “we have not loaded those nodes yet.”
5. **Replace the uncalibrated 100% badge.** Use specific proof labels such as “source count reproduced” and separate source completeness from confidence.

RESULT: done
