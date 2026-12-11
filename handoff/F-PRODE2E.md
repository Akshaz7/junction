# F-PRODE2E (live smoke test of prod; target 30 min). Read FINAL-COMMON.md for the rules.
Judging is in a few hours. Run a Playwright pass (one headless browser, through scripts/heavy.sh) against https://stoa-pro.vercel.app on the flows judges will hit, and FIX small bugs on your branch:
1. Home, then Chat: pick a CubiCasa scan, ask "How many doors?". Check the answer, numbered boxes, How we know, Show calculation panel, Sources, Visualise it (3D), and the "..." menu (Export report, Take-off sheet, Read aloud).
2. Chat on an IFC (AC20): "What is the wall surface area per floor?", "How many doors on level 2?". 3D view.
3. Upload flow: upload a small PDF from data/ (not a judges' file) and wait for ingest; ask "What is this file?" and check that the claims panel works.
4. Projects, then AC20: Graph tab (click a node), Files tab, project ask box.
5. Compare: wipe, overlay, side by side.
6. Tell Stoa: mark one item (then DELETE the mark afterwards).
7. Mobile width 390 px for chat + viewer.
For each: pass/fail, console errors, a screenshot (results/final/PRODE2E/). FIX anything small (UI crash, broken link, layout overflow, console error) on your branch with a test; list anything big under NEEDS. Do not create projects; delete any uploads/marks you create if the UI allows. Commit "F-PRODE2E: ..."; append RESULT with the pass/fail table.


RESULT F-PRODE2E (2026-11-15T04:13:14+02:00): PARTIAL
- Branch `final/prode2e`; commit `c10f00f` — F-PRODE2E: fix calculation image flooding and project thumbnails; record prod smoke.
- Fixed: calculation panel shares one fetched/decoded page across all crops (production opened 222 identical image requests and logged 221 resource failures); project thumbnail helper repairs the legacy `/pages/1.png` links (12 production 404s). General fixes, no document-specific branches.
- Validation: 22 focused Vitest tests passed; TypeScript + Vite production build passed; diff check passed. One headless Chromium at a time through heavy.sh. Optional read-only replay of the fixed build was queued >5 min behind two busy slots, then stopped to finish promptly; reproducible test: `cd web && ../scripts/heavy.sh npx playwright test -c e2e/prode2e.config.ts` (build first). Fixes are committed, not deployed.
- Evidence: `results/final/PRODE2E/report.json`, 26 screenshots, raw console/HTTP log, six recorded answers, source consistency checks. No JavaScript page exceptions; production HTTP failures listed below. API-reported spend: answers $0.024866 + PDF ingest $0.007670.

| Flow | Production result | Evidence |
| --- | --- | --- |
| Home | PASS | Overview/navigation rendered; 01-home.png |
| CubiCasa chat | PARTIAL | 11 doors / 11 boxes; recount=12 disclosed. Evidence, Sources, 3D, export preview + CSV, take-off + CSV worked. Calculation image flood fixed on branch. Read aloud started/stopped; audible output not verified. Actions are direct buttons; no answer ellipsis menu. Screenshots 02–07. |
| AC20 IFC | PASS (UI/source consistency) | Net wall surface 4,880.455604 m2 returned; level-2 doors=21 matches the indexed storey. 3D ready. Geometry not independently measured. Screenshots 08–10. |
| Small PDF upload | PASS | Non-judge 69,074-byte dataset PDF ingested; description and 7-claim calculation opened. Screenshots 11–13. |
| Seeded AC20 project | PARTIAL | Graph search/node details, Files, project ask (21 doors) work. Project chat thumbnail 404s fixed on branch. Screenshots 14–18. |
| Compare | PASS | Side by side images, keyboard wipe, overlay. Screenshots 19–21. |
| Tell Stoa | FAIL | Bubble opens; save POST=500. Markup GET=500 on both upload and scan; pins GET=200. No successful mark ID returned; failed listing prevents confirming whether a partial mark persisted. Screenshots 22–23. |
| Mobile 390 px | PASS | Chat + ready 3D + 2D with 11 boxes; scrollWidth=innerWidth=390. Screenshots 25–27. |

- Reserved final validation file (picked randomly before development, first opened at end): `data/full/junction-dataset/data/ifc_models/resbim-35_model.ifc`, IFC4; native metadata has 6 doors / 4 windows / 25 walls. This is a metadata check, not a production browser or geometric accuracy pass; no tuning/training.
- CROSS-FILE: none outside the web UI/tests and assigned results directory; this requested handoff append is the only main-tree write. No node_modules/shared symlinks staged; no projects created.
- NEEDS-AWAIS: none.
- NEEDS: SERVER inspect production markup GET/POST 500, including migration 010 and logs (missing migration is suspected, not confirmed). Restore markup, rerun save/delete.
- NEEDS: INTEGRATOR deploy this frontend commit; optionally run the read-only built-frontend replay when a heavy slot frees.
- NEEDS: ENGINE inspect negative Dachgeschoss inside-external-wall opening deduction (-5.9327 m2; row net exceeds gross). Graph details still expose raw GUID/IFC fields.
- NEEDS: cleanup upload `uploads__kit-fzk-haus-ac20-fzk-haus-plan-02-dachgeschoss-4725830b292f` if administrative deletion is available (no UI/document DELETE route). Check/remove any partially persisted mark on that exact doc named `Smoke test mark - generated for demo`; save/list both returned 500, so no mark ID was available for deletion.
