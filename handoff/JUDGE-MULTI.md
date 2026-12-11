# JUDGE-MULTI: you are a project manager with a whole project, not one file.
Create a project in the app (Projects) with 3-4 public files of the same building if possible (plans for 2 floors + an IFC, or a PDF set). Ask cross-file questions: total doors across all floors, which floor has more rooms, compare areas, find all drawings with a sauna/kitchen, summary of the project. Check the library/search, the project overview page, history, sharing a chat link (open it in a fresh browser context).


---
JUDGE-MULTI RUN 2026-11-15, started 03:18:52 UTC (deadline 03:58:52 UTC).
Work/evidence root: /Users/akshatthapa/Workspace/wt/judge/multi. Report-only; no code changes or commits.
Selected independent public buildingSMART Duplex Apartment architectural, electrical, and rooms/spaces IFCs, downloaded directly from public GitHub media endpoints (see sources.json when downloads finish). Maximum three uploads, serialized via browser file chooser.
Initial state: home showed Connecting… for about one minute, then Connected workspace; Projects loaded successfully.

FINDING 1 [P1] "Verified" badge on a model with nothing readable and no totals
- Repro: Projects > New project > judge-multi-Duplex Apartment > upload judge-multi-Duplex_A_20110907.ifc using file chooser > Create with 1 file > Overview. Public source: https://media.githubusercontent.com/media/buildingsmart-community/Community-Sample-Test-Files/main/IFC%202.3.0.1%20%28IFC%202x3%29/Duplex%20Apartment/Duplex_A_20110907.ifc . Project id f3fa0c53-4728-4393-8283-84cbb32dca7e.
- Expected vs got: IFC text contains 14 IFCDOOR, 24 IFCWINDOW, 21 IFCSPACE, 4 IFCBUILDINGSTOREY entities, counted independently by parsing STEP records. Overview shows dashes for all totals, "No levels could be told apart yet. Set a level on a file in Files.", and coverage "Model · nothing readable yet" immediately followed by "Verified". A checkmark cannot mean verified if you have read nothing. Initial observation ~2 minutes after create; will retest after model processing.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/10-first-overview-ready.png

FINDING 2 [P0] New public IFC is stored but never ingested; 3D and project quantities unusable
- Repro: same architectural upload and project as finding 1; click the IFC tile in the project sidebar. Doc id uploads__judge-multi-duplex-a-20110907-a39f923d36f8.
- Expected vs got: the 2.38 MB IFC should expose its model and quantities after upload. Viewer says "No 3D view is available for this document." Overview stays unreadable. One read-only status check to GET /api/docs/{id}/ingest returned {"status":"none","step":"none","progress":0,"stages":[],"detail":"no ingestion has run for this document"}, saved in evidence/first-ingest.json. This is not just a slow model conversion: no conversion was started.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/12-model-open-loaded.png

PROGRESS 03:26 UTC: 3 public same-building IFC files uploaded through Playwright file chooser. Project f3fa0c53-4728-4393-8283-84cbb32dca7e contains all three. Source manifest sources.json and independent IfcOpenShell extraction ground-truth-full.json in work dir. Architecture: 14 doors (Level 1 = 6, Level 2 = 8), 24 windows, 21 spaces (10/10/1 roof); summed room areas Level 1 = 141.790615 m², Level 2 = 134.5342624 m². Electrical: 0 doors, 1 roof space, 82 flow terminals; feet / square feet source units. Rooms/spaces: 37 spaces (15 Level 1, 20 Level 2, 2 roof), repeated room names/numbers under different GUIDs. Both architecture and rooms model contain kitchens A103/B103 on Level 1, none labelled sauna; electrical has neither.
Retest ingestion: architectural still status none; electrical and rooms/spaces status running, detail queued, empty stages. Project Files cards show only Model/IFC, no queue/progress state. Library > Search drawings judge-multi currently finds only 1 matching drawing (architecture), while Project lists 3. Holding numerical judgement until asking the app.

FINDING 3 [P0] "Uses all 3 files" project question lands in chat demanding a drawing
- Repro: project f3fa0c53-4728-4393-8283-84cbb32dca7e > ask "judge-multi-doors: How many doors are there in total across all floors of this project? Break down by floor and source file. Do not double-count the same physical door across models. Cite the source objects." > Ask.
- Expected vs got: project box says "Uses all 3 files" and the chat Project content sidebar lists the 3 files, yet chat refuses to send: "Add a drawing first" / "This question needs a drawing or model to read. Your text is kept." No chat id was created. It sends me back to picking a document after I already selected the whole project.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/23-door-answer.png

FINDING 4 [P1] Project membership, library, and chat picker disagree about uploaded files
- Repro: after the three uploads, Library > Search drawings > type judge-multi. Then project > Ask > Choose a document.
- Expected vs got: all three project files should be searchable/selectable with clear processing state. Library reports "1 matching drawings." and the chat picker offers only judge-multi-Duplex_A_20110907 while Project content lists all three. Files cards contain Model/IFC but no queued or failed state. I cannot tell which screen is the source of truth. The other two had queued ingestion at this observation, so a pending label would be honest; silently disappearing them is not.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/20-library-search-judge-multi.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/24-project-document-picker.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/21-files-status.png

Door question follow-up: selecting the only offered architecture document caused the retained question to submit. Chat e311d13e-652f-48bd-a274-c048dd435e2b answered exactly: "This document has no readable drawing data on this server (no plan map, model or text), so I cannot answer questions about it." Cost $0.0000. Honest refusal earns some credit, but no cross-file computation and no door answer. Screenshot evidence/25-selected-file-disabled-send.png (filename reflects an attempted second send after the picker had already auto-submitted).

PASS: Share copied https://stoa-pro.vercel.app/#/chat/e311d13e-652f-48bd-a274-c048dd435e2b after normal clipboard permissions. Opened in a fresh browser context with no existing cookies/storage; saved question and exact refusal answer were accessible. Screenshot evidence/30-fresh-context-shared-chat.png.
Ingestion regression at 03:27 UTC: electrical previously returned running/queued; now GET /api/docs/uploads__judge-multi-duplex-electrical-20121207-94d379775f75/ingest returns status none / "no ingestion has run for this document" (evidence/electrical-ingest-retest.json). State vanished between observations. No root-cause claim; this is the live behavior under concurrent judging.

FINDING 5 [P1] Project chat history is a global junk drawer with no search/filter
- Repro: in project chat e311d13e-652f-48bd-a274-c048dd435e2b click History.
- Expected vs got: find this project’s past work quickly. History mixes all judges/test/rehearsal chats ("break-upload…", "stress stress-r1", "Untitled chat") and offers only "Follow other devices"; no search or project filter. My project chat is present and saved, so persistence works, but thousands of unrelated entries swamp the tool.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/31-history.png

PROGRESS 03:28 UTC (~10 min): project created, all three fresh public files uploaded, door total and room/area comparison asked, library/search/history/share exercised. Share link reopens saved chat in fresh context. No made-up numerical answer observed yet: unreadable-data refusal repeats instead. Electrical ingestion went from queued to none. Continuing with kitchen/sauna search, project summary, graph, compare, changes, and phone/3D affordances.
Room comparison question in chat e311d13e-652f-48bd-a274-c048dd435e2b: "judge-multi-rooms: Compare Level 1 and Level 2 across all three project models. Which floor has more rooms, and what is the total room area on each floor? Separate duplicate space records from physical rooms and cite each source." Exact answer same unreadable-data refusal. Expected architectural spaces tie 10/10, room area sums 141.790615 / 134.5342624 m²; rooms-model duplicate records should be disclosed. Screenshot evidence/32-room-comparison-answer.png.

Kitchen/sauna question in same chat: "judge-multi-kitchens: Find all files in this project that contain a kitchen or a sauna. List the room names and floors, with one citation for each file." Answer exactly the same unreadable-data refusal. Expected architecture and rooms/spaces sources both contain Kitchen A103/B103 on Level 1; electrical has only one Roof space; no IfcSpace LongName in any upload contains sauna. Screenshot evidence/33-kitchen-sauna-answer.png.

Project-summary question in same chat: "judge-multi-summary: Summarize the whole Duplex Apartment project using all 3 files. Explain the building, floors, available disciplines, and missing or conflicting information. State clearly which files you actually read." Answer exactly the same unreadable-data refusal. Screenshot evidence/34-project-summary-answer.png. All four required cross-file question categories were attempted in the live UI; none produced a usable answer.
03:29 UTC: rooms/spaces ingestion also regressed from running/queued to status none / no ingestion has run (evidence/rooms-ingest-retest.json). This strengthens finding 2: two accepted ingesting uploads lost their queue/status and did not produce readable data.

Creativity surface check: Compare versions exposes side-by-side, Wipe, Overlay and Show in 3D, and says "Compared item by item from the saved 3D edits. No AI was used. Edited versions are generated from 3D edits, not issued drawings." That provenance warning is good. This selector has only four seeded edited documents, so none of my fresh files can use this flow yet. Overlay mode exercised; evidence/35-compare.png and evidence/36-compare-overlay.png. Separate Changes screen offers two arbitrary document selectors.

Changes observation: live change feed lists both new electrical and rooms uploads as "New document" while Version A/B selectors still offer only the architectural file among judge-multi files. Same inconsistency as finding 4, not a separate issue. Tools exposes sourced Finnish fire-exit suggestions and acknowledges inference on seeded models; testing checks on the public upload next.

FINDING 6 [P1] Rules report "Checks complete" against an unreadable model
- Repro: Tools > Search drawings judge-multi > Drawing judge-multi-Duplex_A_20110907 > Run checks. Same public source URL as finding 1; doc uploads__judge-multi-duplex-a-20110907-a39f923d36f8.
- Expected vs got: explain checks could not inspect the model because it has no extracted geometry/text. Got "Checks complete. No findings were returned by the available rules." followed by "No saved findings. Run checks to inspect this drawing." and "No sourced advice for this drawing." It implies completion without saying zero readable inputs; then asks me to run what I just ran.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/40-checks-no-readable-data.png

FINDING 7 [P1] Graph has 659 items while Overview/chat claim nothing readable
- Repro: same three-file Duplex project > Graph, wait for load (~8.7 s on retest; first load request took 28.6 s per browser performance entries), then Overview.
- Expected vs got: one consistent project data model with honest coverage. Graph displays "659 Items", "1,234 Links", "0 Linked across files", "0 Values agree", "0 Open issues", "50 Check these" and three file clusters. Overview still shows all total fields as dashes and all three files "Model · nothing readable yet" / "Verified"; chat cannot read any. There is data somewhere, but the product cannot turn it into a project answer or tell me why these screens disagree.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/42-graph-final-state.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/43-overview-retest.png

Graph positive/limitation: Search the graph "Kitchen" returns 6 Kitchen/Room results, matching 2 architectural + 4 duplicate rooms-model IfcSpace records. Clicking the first correctly identifies architecture room A103 with IfcSpace source GlobalId 0BTBFw6f90Nfh9rP1dlXr$ and source file. Useful independently validated retrieval! However floor is null/missing (local IFC containment proves Level 1), no area appears, and overview/chat remain empty. Screenshot evidence/45-graph-kitchen-search.png and evidence/46-graph-kitchen-details.png. Graph provides "Show in drawing", "Show in 3D", "Ask about this" buttons.

Graph follow-through: "Show in 3D" on validated kitchen A103 opens "No 3D view is available for this document." (evidence/47-kitchen-show-in-3d.png), so source tracing stops before visual verification. "50 Check these" opens a list explaining "These could not be matched to an item in another file. Open one to see where it is." This honesty is good, but same-building room numbers A103/B103 in architecture and the rooms model remain unlinked; no project total can be reconciled. evidence/48-cross-file-check-candidates.png.

PASS/qualification to finding 5: Project > Chats correctly scopes the saved conversation to this project and reopens it. The header History popover is the global unsearchable list; the dedicated project Chats tab is a working workaround. Screenshot evidence/49-project-chat-history.png.

FINDING 8 [P1] Reopening a project’s saved chat drops the project context
- Repro: Projects > judge-multi-Duplex Apartment > Chats > saved judge-multi-doors conversation.
- Expected vs got: retain the project breadcrumb and all-three-files context for follow-ups. Reopened URL becomes https://stoa-pro.vercel.app/#/chat?chat=e311d13e-652f-48bd-a274-c048dd435e2b (no project parameter), heading is just Chat, Project content sidebar disappears, only architecture document chip remains. Initially it was #/chat?chat=e311d13e-652f-48bd-a274-c048dd435e2b&project=f3fa0c53-4728-4393-8283-84cbb32dca7e with the project name and 3 files visible. Messages survive; working scope does not.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/53-reopened-chat-project-scope-lost.png

Phone/browser check: Pair a phone produces a QR/link, desktop button changes to Paired, and the link opens in a fresh mobile-emulated Chromium context (390×844). First observation was transient white during loading; on retry with a wait for actual body content, it says "Paired. New chats from your other device open here." and renders the responsive chat UI. No blank-page defect claimed. Evidence/50-pair-phone.png and evidence/54-phone-pair-retry.png. Physical-device camera/AR not tested.

PASS: desktop-to-mobile browser handoff works. New desktop chat 2bb88235-0191-4003-80ca-13095092a46d, "judge-multi-phone-handoff: How many doors are in this building?", automatically opened on the paired fresh mobile context at the same chat id and streamed the saved refusal answer with $0.0000. Evidence/56-phone-chat-handoff.png and evidence/57-desktop-chat-handoff.png. Phone pairing was then unpaired through the UI and the mobile context closed. This is a working creative feature, even though it carries an unusable model answer.

Final consistency check 03:34 UTC: Data > Search documents judge-multi also returns Files (1), architecture only, while the project retains 3 files. This persists well beyond the upload moments; evidence/59-data-search-three-files.png.
Clarification to finding 2 wording: status none proves the current server exposes no ingestion record; it does not prove a background process never started. Withdraw the earlier inference "no conversion was started." The observed defect is that accepted uploads never became readable during this run and two visible queued states disappeared; the cause was not established. No code diagnosis or fix attempted.

PROGRESS 03:35 UTC: test run complete in ~16 minutes, within the 40-minute box. Eight findings: 2 P0 and 6 P1. Exercised Projects/create/upload/files/overview/graph/chats, four project question types, source viewer/3D failure, Library search, global and project history, fresh-context sharing, Compare overlay, Changes, Tools rules/advisor, Data search, workspace Overview, and paired mobile-browser chat handoff. All finding screenshot paths were checked to exist. No code changes, commits, or extra uploads; only three public files.

SCORECARD
- ACCURACY: 2/10 (25%). Four cross-file questions on three valid public IFCs produced zero usable project answers. Refusals were honest and Graph found correct kitchen records, but a project manager still leaves without the door total or floor comparison.
- VISUAL VERIFIABILITY: 2/10 (25%). Fresh files had no usable drawing/3D evidence or overview totals, while coverage called unreadable files "Verified". Graph exposes useful source IDs, but "Show in 3D" cannot show the actual object.
- CREATIVITY: 7/10 (25%). Graph search/source drilldown and the desktop-to-mobile browser handoff actually work and go beyond a chat box. Comparison modes and sourced-rule tools add ambition, although my fresh project could not use them meaningfully because the model data never became usable.
- LOW INFERENCE COST: 6/10 (25%). Every tested refusal showed $0.0000, and the comparison UI explicitly identifies its deterministic path. I could not verify a successful free count on my files, so cheap failed answers do not establish an efficient working pipeline.
- EQUAL-WEIGHT TOTAL: 42.5/100 (4.25/10). As a project manager I would not adopt this build: it stores the project and transports the conversation, but cannot answer the project.

TOP 5 FIXES
1. Make fresh IFC ingestion finish reliably, with durable job state, readable quantities, and a working scene; surface failures and recovery in the UI. Reproduce on the exact 2.38 MB architecture file and the two companion models before celebrating seeded demos.
2. Make "Uses all 3 files" true: send the entire project scope into chat and preserve it when opening project history or a shared project conversation. Remove the redundant document-selection trap.
3. Feed Graph, Overview and chat from consistent extracted data, including IFC storey containment, normalized units, room areas, and explicit duplicate/cross-file reconciliation. Graph already finds my kitchens while chat says it can read nothing; connect those capabilities.
4. Replace "Verified" and "Checks complete" with truthful coverage states when there are no readable inputs or applicable checks. Do not imply a clean project merely because nothing was inspected.
5. Make Data, Library, chat pickers and project membership agree, including pending/failed uploads, and add searchable project-aware history. I should not need four screens to discover whether a file exists.

RESULT: done

## ROUND 2

Started 2026-11-15 04:02 UTC; fixed backend build specified by coordinator: 9de343f. Deadline 04:37 UTC. Retesting all eight round-1 P0/P1 findings first, using the original persisted project and locally retained source files; then two unseen public files, max three uploads total. One headless Chromium, app/API request starts serialized at least 9.3 seconds apart (request log evidence/round2/requests.jsonl). Report only: no product code edits or commits.

PROGRESS 04:10 UTC: original project and files survive. Overview now reads all three and correctly reports architecture 14 doors (Level 1=6, Level 2=8), 24 windows, room areas 142/135 m² rounded. However the project headline reports 7 storeys/58 rooms/1,222 m² across overlapping models; examining duplicate handling. Two fresh same-building Clinic source files downloaded (13.0 MB architecture, 6.8 MB electrical); independent IfcOpenShell counts completed locally before upload. No uploads yet.
Timestamp correction: the preceding progress entry was written at 04:04 UTC, not 04:10 UTC (clock verified 04:04:50 UTC).

RETEST finding 1 [P1] — FIXED on original files.
- Repro: original project f3fa0c53-4728-4393-8283-84cbb32dca7e > Overview. Same three public Duplex source URLs retained in sources.json.
- Got: all three now have readable coverage (architecture “Model · rooms, doors, windows, 4 levels”), and quantities appear. Architectural floor rows correctly show 10/10 rooms, 6/8 doors, 142/135 m² rounded from independently checked 141.790615/134.5342624 m². The specific “nothing readable yet” plus “Verified” contradiction is gone.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/03-original-overview-tab.png

RETEST finding 3 [P0] — STILL BROKEN at the project entry point; numerical fallback improved.
- Repro: same project > question “judge-multi-r2-doors: How many doors are there in total across all floors of this project? Break down by floor and source file. Do not double-count the same physical door across models. Cite the source objects.” > Ask.
- Got: “Uses all 3 files” still lands on “Add a drawing first” / “This question needs a drawing or model to read. Your text is kept.” Selecting architecture from Choose a document submits the retained question as chat 17308a1f-1d12-4315-8c6b-23d9e2d59ab6. Fallback now correctly answers “14 doors, grouped by level.” with Level 1=6 and Level 2=8, 14 sources and $0.0000. It does not give the requested per-source audit or establish all-three-file scope. Better than round 1, but the explicitly promised project workflow still fails.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/04-project-question.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/08-door-answer-final.png

FINDING R2-1 [P0] Building headline adds overlapping records and calls them storeys/rooms/area
- Repro: original three-file Duplex project > Overview, no uploads or changes required.
- Expected: reconcile the same building or clearly label source-record totals as unreconciled. Original local IFCs have 4 architectural storeys (T/FDN, Level 1, Level 2, Roof), with companion models referring to the same Level 1/Level 2/Roof; they do not create seven physical storeys. Architecture has 21 space records; rooms model 37 includes repeated same level/number/name pairs under different GUIDs (20 unique triples). Electrical contributes one roof space already represented elsewhere.
- Got: unqualified headline “7 Storeys”, “58 Rooms”, “1,222 m² Floor area”. The rows split architectural Level 1 from “Level 1 (XYZ)” and likewise Level 2/Roof. This is summing overlapping views of a building into a larger imaginary building. Conflict cards lower down do not make the headline quantity safe.
- Evidence: independently parsed retained sources in ground-truth-full.json/ground-truth-counts.json; exact duplicate groups extracted locally in this retest. Screenshot /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/03-original-overview-tab.png.

Visual retest caveat at 04:07 UTC: initial Visualise it hit the UI's “3D model took too long to load (60 seconds). Try a smaller model.” Request log shows /scene at 04:05:53 but /files/scene.glb did not start until 04:07:16, after multiple serialized supporting requests. This run's deliberate <=7 req/min pacing can itself cause that timeout, so do not count it as evidence of server slowness or a new 3D failure. Ingest response for original architecture is now status=ready, readable=true, all six recorded stages successful (responses.jsonl). Retrying viewer with warm metadata before final classification.

FINDING R2-2 [P0] Floor comparison is answered with one unrelated room and stamped 100% verified
- Repro: chat 17308a1f-1d12-4315-8c6b-23d9e2d59ab6, follow-up “judge-multi-r2-rooms: Compare Level 1 and Level 2 across all three project models. Which floor has more rooms and what is the total room area on each? Separate duplicate space records from physical rooms and cite every file actually read.”
- Expected: architecture Level 1/2 each has 10 spaces; source stored areas sum 141.790615/134.5342624 m²; companion rooms model has duplicates to explain. Or explicitly decline unsupported project scope.
- Got exact: “The area of Room on Level 1 is 3.80 m². Room (B105, Level 1): 3.80 m².” Then “Verified · 100%”, one source, $0.0041. One room's footprint is no answer to a two-floor/all-model comparison. “Margin not known — The full set of source quantities does not reproduce this answer” appears in the same card as the 100% badge. I am not claiming the individual footprint itself is wrong; the selected scope and answer are wrong and no requested comparison was done.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/17-room-comparison-answer.png.

RETEST finding 5 [P1] — STILL BROKEN (working project Chats workaround remains).
- Repro: original project-scoped round-2 chat > History; wait for the actual list, dismiss with Escape.
- Got: global list still mixes judge-qs/judge-mep/judge-skeptic, break-* and Untitled chat entries with this project's conversation. No search or project filter, only “Follow other devices”. This is not a persistence defect, just a useless project working-history surface.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/16-history-retest.png.

PROGRESS 04:10 UTC: original-data retest shows real extraction/count recovery, but project Ask still requires a single-document rescue and the floor-comparison answer is wrong in scope with a 100% badge. History remains global. Viewer timing is constrained by this run's deliberately strict request pacing; no server-performance claim is being made from those timeouts. A passive cache of already-fetched immutable scene/plan assets was added in the judge's browser harness (routing disables the browser's normal HTTP cache), without changing or synthesizing any app data. Remaining original retests: Library cross-check, rules, graph, project-chat reopening.

Cross-file kitchen retest, same round-2 chat: “judge-multi-r2-kitchens: Find all files in this project that contain a kitchen or a sauna. List room names and floors with a citation for each file. State which files you read.” Exact answer: “The facts don't show any kitchen or sauna, so I can't list any.” It then says “They only give 21 rooms by number ... with no room names, floors or file names.” It displays Result 21, Estimate 69%, $0.0032. The original sources DO contain Kitchen A103/B103 on Level 1 in architecture and duplicate room-model entries; Overview now has floors and Graph found the kitchen names in round 1. This is another retrieval/scope miss, not an absence of kitchens in the public models. Evidence: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/21-kitchens-final.png.

RETEST finding 2 [P0] — PARTLY.
- Extraction/quantities are FIXED for original architecture: live /ingest response is ready/readable with successful ifc_index/ifc_scene/ifc_plans/usdz/quantity_checks/wall_geometry stages, and UI answers the 14-door count correctly. Original companion files now contribute readable quantities too.
- Visual result remains unconfirmed: repeated UI scene timeouts occurred, but the harness serializes every supporting artifact call to obey <=7 req/min, and scene.glb requests were delayed beyond the 60-second UI timer. Cannot fairly call these server/model failures; cannot award a visually verified pass either. Kept original files, used no reupload. Screenshots /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/13-history-and-3d-timeout.png and /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/22-warm-3d.png; live ingest response saved in responses.jsonl.

RETEST finding 6 [P1] — FIXED on the original source.
- Repro: Tools > Drawing original judge-multi-Duplex_A_20110907 > Run checks.
- Got: “Checks complete.” now accompanies 5 sourced suggestions with element counts and levels (door width/height and check-clear-width warnings), plus advisor cards citing Decree 241/2017 §4. The model is readable and the result is no longer an empty clean-looking report against no inputs. This retest does not establish behavior on a currently unreadable file; it establishes the original failing file now runs useful checks. No independent judgement of legal applicability to this sample building.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/24-rules-final.png.

Fresh-file selection correction: Clinic architecture is already present under other judges' uploads in the shared library. Downloaded Clinic and WILLEMSEN candidates were NOT uploaded. Using two new, compact, semantically labelled Schependomlaan XELLA floor models instead: XELLA-1e verdieping.ifc (564,479 bytes) and XELLA-Begane grond.ifc (596,450 bytes), public URLs/hash manifest in evidence/round2/xella-sources.json. Independent IFC parse: each has 37 IfcWallStandardCase and 1 IfcBeam, one storey; 710/749 IfcBuildingElementPart respectively; neither declares IfcDoor/IfcWindow/IfcSpace. Names, GUIDs and storeys saved in xella-truth.json. These are the actual two intended new uploads; no source transformations.

RETEST finding 4 [P1] — FIXED for the original three uploads.
- Repro: Library > Search drawings (judge-multi); round-2 project chat > Choose a document.
- Got: Library explicitly says “3 matching drawings.” and names architecture, electrical, rooms/spaces. All three are also in the project-specific chat picker. Membership now agrees for these already-processed files. Pending-state behavior will be checked on new uploads.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/25-library-retest.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/05-picker.png.

PROGRESS 04:16 UTC: retested original coverage (FIXED), ingestion/visual (PARTLY, visual timing confounded by pacing), project Ask (STILL BROKEN), membership/search (FIXED), global History (STILL BROKEN), rules (FIXED on the now-readable original). Project-history link now includes the project parameter; confirming the loaded sidebar, then retesting Graph. No new uploads yet; two XELLA files ready with independent 37-wall/1-beam ground truth on each floor and no overlapping element GUIDs.

RETEST finding 8 [P1] — FIXED for project Chats reopening.
- Repro: original project > Chats > original round-1 judge-multi-doors conversation.
- Got loaded URL https://stoa-pro.vercel.app/#/chat?chat=e311d13e-652f-48bd-a274-c048dd435e2b&project=f3fa0c53-4728-4393-8283-84cbb32dca7e . Project content sidebar remains “judge-multi-Duplex Apartment”, 3 files. The visible refusal messages are the saved round-1 answers, not newly generated refusals in this retest. This fixes lost working context on reopening; it does not fix the separate project Ask/send issue.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/27-reopened-chat-ready.png.

RETEST finding 7 [P1] — PARTLY.
- Repro: original project > Graph > search Kitchen; compare with Overview and the freshly generated kitchen answer in round-2 chat.
- Got: Graph now has 1,003 Items, 4,342 Links, 2.2% Linked across files, 0% Values agree, 50 Check these. Kitchen search exposes six “Kitchen / Room · Level 1” results plus two Kitchen/Room results without a displayed level. Overview now reads the models, so the original Graph-versus-empty-Overview defect is improved, and floors now appear in Graph search. Chat nevertheless says there are no room names/floors and cannot find kitchens already visible here. Extraction is still not consistently consumed across surfaces.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/28-graph-retest.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/29-graph-kitchens.png ; kitchen answer 21-kitchens-final.png.

All eight original P0/P1 findings have now been retested before starting new uploads: FIXED 1/4/6/8; STILL BROKEN 3/5; PARTLY 2/7. Visual portion of 2 remains inconclusive under request pacing, explicitly not a server failure claim.

PROGRESS 04:20 UTC: fresh project 998f508d-e17a-4e8a-862d-48debe9c5d08 (“judge-multi-r2-Schependomlaan two floors”) created via UI. Upload 1/2, judge-multi-r2-XELLA-Begane grond.ifc, doc uploads__judge-multi-r2-xella-begane-grond-484298868819, finished processing before upload 2: live /ingest ready/readable, all stages successful, $0 ingestion, updated 04:19:41 UTC (~11 seconds after upload response). State saved first-new-ingest.json. This is a real cold-file ingestion recovery, not just old-file backfill.

Fresh upload 2/2: judge-multi-r2-XELLA-1e verdieping.ifc, doc uploads__judge-multi-r2-xella-1e-verdieping-e5ff651e200e, uploaded through Files > Upload file chooser only after first file was confirmed ready. Live ingest ready/readable, all stages successful, $0, updated 04:20:55 (~10 seconds after upload response). Saved second-new-ingest.json. Both unseen files processed successfully; total uploads this round=2, neither exceeds 0.6 MB.

FINDING R2-3 [P1] “Cross-checked” and “6 agree” are manufactured from absent quantities on non-overlapping floors
- Repro: new project 998f508d-e17a-4e8a-862d-48debe9c5d08 > Overview, using the two public source URLs in xella-sources.json.
- Expected: one file contributes BEG, the other 1STE. Neither source declares rooms, doors or windows; say that those quantities are unavailable from semantic classes, and do not imply independent corroboration of either floor.
- Got: headline correctly says 2 storeys and dashes for quantities, but both level rows say “2 files”. Six “Sources agree” rows compare missing rooms/doors/windows as zero versus zero, calling each “Matches”. Both file coverage badges say “Cross-checked”, and summary “6 agree”. There is no shared storey GUID or element GUID and each source has only its own storey. You have cross-checked absence, not the building. Independent class/storey/GUID evidence in xella-truth.json.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/34-new-overview.png.

FINDING R2-4 [P0] Fresh two-file project submits, but only one file reaches the answer
- Repro: project 998f508d-e17a-4e8a-862d-48debe9c5d08 > Ask “judge-multi-r2-totalwalls: Count the walls in this two-floor project. Break down by file and floor, give the combined total across BOTH files, and cite the sources. Count wall assemblies, not their individual block parts.” Chat e914cd6d-80e7-4065-bf9b-03616e1e8391.
- Expected: 37 wall assemblies in BEG + 37 in 1STE = 74, with distinct source GUIDs (no overlap). Each file also has one beam and many IfcBuildingElementPart blocks, deliberately excluded.
- Got exact: “The model has 37 walls in total.” Then “The facts don't split walls by file or floor, so I can't give that breakdown or a per-file combined total.” Result 37, one source, Estimate 69%, $0.0031. The saved live SSE answer has doc_ids containing ONLY uploads__judge-multi-r2-xella-begane-grond-484298868819; trace says it explores that one document. Project sidebar still says two files. This is an honest partial limitation in the prose, not a claim that the project has exactly 37; the P0 is the broken all-files question flow after successful fresh ingestion.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/37-new-wall-answer-final.png. Raw response: new-responses.jsonl.

Qualification to retest finding 3: fresh project Ask did auto-submit without the old Choose a document trap. The original project trap was observed earlier on this same fixed build; the fresh path is improved in submission, but still narrows to one file and cannot deliver a project total. File 35-new-project-question-trap.png is therefore a submission-state screenshot, NOT evidence of a fresh-project trap (misleading filename only).

PROGRESS 04:22 UTC: two unseen XELLA files both finish cold ingestion in ~10–11 seconds at $0 each. New project recognizes two storeys. Project wall question auto-submits but only first file reaches the SSE answer (37 walls); requested combined 74 and floor/file split are not delivered. New misleading provenance: missing semantic counts are compared as 0/0 and labelled “Cross-checked”. Testing explicit inclusion of both files, sharing, and a paced/cached source-viewer retry before final scoring.

PASS — Explicitly selecting both files makes the cross-file count work, for free.
- In chat e914cd6d-80e7-4065-bf9b-03616e1e8391, Add to question > Include a document > select BEG; repeat > select 1e verdieping. Both chips are visible. Ask “judge-multi-r2-both: How many wall assemblies are in total across these TWO attached IFC files? Give each file count and their sum. Do not count the individual IfcBuildingElementPart blocks as walls.”
- Exact: “74 walls in total across the 2 selected models.” It gives 37 from each file with two citations, $0.0000. This independently matches IfcOpenShell (37+37, distinct GUID sets). SSE doc_ids now contains both sources. Proper credit: a real multi-file deterministic counting capability exists. The project-entry routing fails to select the scope for the user; this is a usable manual workaround to R2-4/finding 3.
- Caveat: “0 have numbered boxes” and “Estimate · 69%” remain, with raw upload IDs in the answer. No false fully-verified count claim here; source quantities are correctly counted.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/38-both-documents-selected.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/39-both-documents-answer.png.

PASS/qualification — fresh-context sharing retains both saved answers.
- UI Share copied https://stoa-pro.vercel.app/#/chat/e914cd6d-80e7-4065-bf9b-03616e1e8391 . Opened in a fresh Chromium context (no prior storage/cookies) in the same single browser, under the same shared pacing gate. The 37-wall partial answer and correct 74-wall answer with both sources and costs reopen successfully.
- The share URL omits project= and the fresh view has no Project content sidebar, unlike the project Chats reopening fix. Saved evidence is shareable; project working context is not fully carried by this link. No follow-up scope claim without asking a follow-up there.
- Screenshot: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/40-fresh-context-share.png.

FINAL RETEST UPDATE finding 2 [P0] — FIXED (supersedes earlier PARTLY).
- Removed the test-induced viewer bottleneck by prefetching the exact original server scene.glb/elements.json through the same paced read-only API and replaying only those real, byte-identical immutable responses from browser memory (normal HTTP cache is disabled by Playwright routing). No source/model/app data modified; this is a warm-cache rendering test, not a latency benchmark. Prefetch status 200, scene.glb 657,992 bytes, elements.json 143,130 bytes (original-prewarm.json).
- Original chat > first door answer > Visualise it now renders the Duplex building, orange highlighted doors, “Doors 14”, storey selection, dimensions and numbered Door marker. Architecture's ingestion, quantities and 3D are recovered. Earlier 60-second timeouts were not fair evidence against the fixed backend under this harness.
- Screenshot inspected visually: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/41-original-cached-viewer.png ; count and model together: 42-door-count-and-3d.png.
- Updated final original-finding tally: FIXED 1,2,4,6,8 (five); STILL BROKEN 3,5 (two); PARTLY 7 (one). Finding 3 has a working explicit-multiple-document workaround, proven on fresh files.

PASS — Whole-project summary with both files explicitly attached is accurate and useful.
- Same fresh chat, both document chips retained after reopening. Asked “judge-multi-r2-summary: Summarize BOTH attached floor models: floors, discipline, quantities safely known, and missing information. State which files you actually read.”
- Got: “I read both IFC models: the ground floor (storey BEG, 788 elements) and the first floor (storey 1STE, 749 elements), both modelling Silka calcium-silicate (kalkzandsteen) masonry.” Correctly describes wall assemblies/block parts and names the source materials. Reports 421.16 m over 628 ground-floor block parts and 385.12 m over 588 first-floor parts, explicitly saying these are block lengths, not wall runs. Independent local IfcOpenShell sum confirms 421,159 mm over 628 Length properties and 385,120 mm over 588, with source length scale 0.001: 421.159 m and 385.120 m. Material names also match. Audit saved summary-independent-audit.json.
- Cost $0.0518, two sources; descriptive evidence card honestly says 1 of 8 claims verified, 7 read only, 0 inferred, with no measured accuracy claim. Missing-information prose is limited to what was reported, rather than inventing rooms or doors. This is a real step up from round 1.
- Screenshots: /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/43-project-summary.png ; /Users/akshatthapa/Workspace/wt/judge/multi/evidence/round2/44-summary-final.png.

Method/limits and final audit:
- Browser explicitly closed at 04:29:38 UTC (BROWSER_CLOSED); both original and fresh sharing contexts closed. Startup harness briefly left an idle Chromium process from the non-interactive launch; it was terminated when detected before substantive retesting, with no app requests from that idle process. All actual live-app tests used the same single headless Chromium thereafter. No sub-agents, app-source edits, fixes, commits or pushes.
- Two uploads total, serialized, first ready before second; exact source manifests and local truth retained. Other downloaded candidates were never uploaded. No files under junction/data or refs were used.
- Final request audit is evidence/round2/request-audit.json (regenerated below); all app request starts have at least ~9.299 seconds between them, at most 7 per rolling 60 seconds. Cached immutable asset responses do not make new server requests. No observed HTTP 429/5xx in the captured test responses; startup/scene timeouts under this deliberate pacing are not counted as app/server failures.
- Source-viewer pass is a warm-cache correctness check, not a speed benchmark. Fresh share view exposed a transient startup connection timeout under pacing; no connectivity defect is claimed. Physical-device AR was not retested.

Final round-1 disposition:
| Round-1 finding | Round-2 result | Evidence |
|---|---|---|
| 1 unreadable coverage labelled Verified | FIXED on original files | 03-original-overview-tab.png |
| 2 ingestion/quantities/3D unusable | FIXED, rendering confirmed with real cached assets | 42-door-count-and-3d.png; first/second-new-ingest.json |
| 3 project Ask requires document / misses whole-project scope | STILL BROKEN at project entry; manual two-chip workaround works | 04-project-question.png; 37-new-wall-answer-final.png; 39-both-documents-answer.png |
| 4 project/library/picker disagree | FIXED for original processed files | 25-library-retest.png; 05-picker.png |
| 5 global unsearchable History | STILL BROKEN; project Chats workaround works | 16-history-retest.png |
| 6 empty Checks complete on unreadable model | FIXED on original file, now actually readable and checked | 24-rules-final.png |
| 7 Graph data unavailable to Overview/chat | PARTLY; Overview recovered, chat still misses known Kitchen names/floors | 29-graph-kitchens.png; 21-kitchens-final.png |
| 8 project Chats reopening drops project scope | FIXED for that path; shared link still omits project sidebar | 27-reopened-chat-ready.png; 40-fresh-context-share.png |

SCORECARD
- ACCURACY: 4/10 (25%). The fixed build correctly counts 14 doors and 74 walls and produces an independently checked two-file summary. But project entry drops a file, floor comparison answers one room, kitchen search misses known rooms, and Overview invents seven physical storeys from overlapping models; I still cannot trust project totals.
- VISUAL VERIFIABILITY: 5/10 (25%). Actual 3D door highlighting, source citations and Graph floor/name retrieval now work on my original files. “Verified · 100%” on a wrong-scope answer and “Cross-checked” on absent quantities still undermine the core claim, and the fresh 74-wall answer has zero numbered boxes.
- CREATIVITY: 8/10 (25%). Graph, sourced checks, 3D, project files and shareable evidence are useful features beyond a chat box. Reliable cold ingestion and a working explicit multi-file count now make that ambition tangible, though too much scope management is left to the user.
- LOW INFERENCE COST: 8/10 (25%). Both fresh ingestions and the correct 14-door and 74-wall counts were $0.0000. The broken-scope 37-wall answer cost $0.0031 and the accurate project summary $0.0518, with costs visible; cheap successful deterministic work is now demonstrated.
- EQUAL-WEIGHT TOTAL: 62.5/100 (6.25/10), up from 42.5/100 in round 1. Substantial pipeline recovery, but I would still reject this as a trustworthy whole-project quantity tool until scope and verification stop misleading me.

TOP 5 FIXES
1. Pass every project file into Project Ask automatically, using the same scope as the successful explicit two-chip 74-wall count. Preserve that working project scope through shared links as well as Project Chats; do not make me rescue the product by selecting everything again.
2. Reconcile source levels, units and duplicate spaces before showing building totals. My three views of one Duplex are not seven storeys or 58 physical rooms; show unreconciled alternatives when identity is uncertain.
3. Make query routing honor the requested task and source fields: two-floor totals must not become B105's footprint, and kitchen lookup must read IfcSpace names/storeys that Graph already exposes. Answer the aggregation or clearly refuse it before emitting a numeric result.
4. Tie verification to scope and actual independent evidence. No “100%” for an unanswered comparison and no “Cross-checked” from missing 0/0 values across unrelated floors; the summary's explicit verified/read-only claim breakdown is a better direction.
5. Finish multi-file visual evidence: highlight and enumerate all 74 counted walls across both models, link each file/floor subtotal to its objects, and show readable file names instead of raw upload IDs. Make a project total as easy to inspect as the working 14-door view.

RESULT: done
