# F-QA (Codex) — play the judge: hard questions on large, complex files, find what breaks

Worktree: /Users/akshatthapa/Workspace/wt/qa on branch final/qa. Read FINAL-COMMON.md first.
The founders want "complex drawings done correctly" and "100% verifiable". Build a judge-style test set and run it repeatedly so the other workers' fixes can be measured:
1. Pick the largest/most complex NON-PDF files in data/ and artifacts/ across formats (big IFCs incl. MEP/plumbing/structure, multi-storey models, dense raster scans, DXF sets). For each write 8–15 realistic site-manager questions: counts per storey, building services (pipes/ducts/sprinklers/lights), structure quantities, properties (fire ratings, materials, widths), schedules, areas, "what do I need to order", "are there mistakes", across-file questions (two drawings of the same building), comparisons between versions. Write expected answers ONLY where you can compute them independently from the raw file (ifcopenshell queries, plan-map counts you verify by viewing the image) and record how; otherwise mark expected=null (judged by checks: abstains honestly, cites evidence, no jargon, has a reasoning card).
2. scripts/judge_hard.py runs the set against the local engine (engine.answer.answer) with a budget cap (≤ $4 per full run), records per question: correct/incorrect/honest-abstain, latency, cost, has citations, has reasoning card + label, jargon found (IFC class names, GUIDs, "DN0"), formatting (bold first line, ≤4 bullets). Output results/final/QA/run-<time>.json + a short markdown summary of the top 15 failures with the likely owning area (MEP, PROPS, PROJECTS, MISTAKES, SCANSYM, ORDER, PERF, SCALES, CHANGES, 3D, ROBUST).
3. Run it now on main (baseline), then every ~60 minutes on whichever final/* branches have new commits (check with git log in /Users/akshatthapa/Workspace/wt/*), appending results. Append a short status line to this file after each run.
Do not fix engine code yourself; your product is the test set, the runner and the failure reports. Hold out 20% of the questions (random, fixed seed, list in the file) that you never show to anyone — report them separately as the generalisation check.
Owns: scripts/judge_hard.py, results/final/QA/*, engine/tests/data/judge_hard*.jsonl.

STATUS F-QA (2026-11-14T20:11:47+00:00): main@60efc46c0671, mode=code, public: 1/1 numeric, 0 honest-abstain/1; provider-reported $0.000000; report results/final/QA/run-20261114T201141432799Z.json.

PAUSED 22:18 by LEAD: Codex worker stopped; all its work so far is in WIP commit aa436a7 on final/qa (worktree /Users/akshatthapa/Workspace/wt/qa). To resume: read this brief, `git -C /Users/akshatthapa/Workspace/wt/qa log --stat -3`, and the tail of /Users/akshatthapa/Workspace/junction/logs/F-QA.log for its last step; continue from there.

STATUS F-QA (2026-11-14T21:14:48+00:00): 5018513d3a1af17ae4163e6a5438eddded26c9ba@5018513d3a1a, mode=code, public: 3/20 numeric, 4 honest-abstain/24; provider-reported $0.000000; report results/final/QA/run-20261114T211300328625Z.json.

STATUS F-QA (2026-11-14T21:16:16+00:00): a5a44093822e0587e59e0f03da52492fff0167e5@a5a44093822e, mode=code, public: 24/35 numeric, 4 honest-abstain/37; provider-reported $0.000000; report results/final/QA/run-20261114T211448354072Z.json.

STATUS F-QA (2026-11-14T21:16:20+00:00): main@9d244d220e8e, mode=code, public: 51/71 numeric, 31 honest-abstain/120; provider-reported $0.000000; report results/final/QA/run-20261114T211048162334Z.json.

STATUS F-QA (2026-11-14T21:17:06+00:00): c6c37806f3f06f9d0eabda3c0a3e9f72b2c65c5a@c6c37806f3f0, mode=code, public: 4/7 numeric, 2 honest-abstain/11; provider-reported $0.000000; report results/final/QA/run-20261114T211616062241Z.json.

STATUS F-QA (2026-11-14T21:17:07+00:00): faae60b314822253036dbb4bc52a46945fbfa130@faae60b31482, mode=code, public: 0/1 numeric, 0 honest-abstain/1; provider-reported $0.000000; report results/final/QA/run-20261114T211706298780Z.json.

STATUS F-QA (2026-11-14T21:17:16+00:00): f2df35d0715252e6aeb613e502d25e606e803c04@f2df35d07152, mode=code, public: 0/8 numeric, 14 honest-abstain/20; provider-reported $0.000000; report results/final/QA/run-20261114T211707722217Z.json.

STATUS F-QA (2026-11-14T21:17:38+00:00): 1906d78cdfa9ac81a3a9a0b93e300c2f2c99a612@1906d78cdfa9, mode=code, public: 0/0 numeric, 6 honest-abstain/9; provider-reported $0.000000; report results/final/QA/run-20261114T211716835573Z.json.

STATUS F-QA (2026-11-14T21:17:58+00:00): b965344e5ec5294ea60d3f05f1101044538497fa@b965344e5ec5, mode=code, public: 0/0 numeric, 4 honest-abstain/9; provider-reported $0.000000; report results/final/QA/run-20261114T211738750280Z.json.

STATUS F-QA (2026-11-14T21:18:04+00:00): e61c1b40e0f8add3a93fc69dce7ff8b5b03cb2ac@e61c1b40e0f8, mode=code, public: 0/0 numeric, 3 honest-abstain/5; provider-reported $0.000000; report results/final/QA/run-20261114T211758869473Z.json.

STATUS F-QA (2026-11-14T21:18:19+00:00): 872cf77bea0ddb2dda30b058d353ad20039cbfad@872cf77bea0d, mode=code, public: 8/8 numeric, 2 honest-abstain/13; provider-reported $0.000000; report results/final/QA/run-20261114T211804617909Z.json.

STATUS F-QA (2026-11-14T21:18:40+00:00): main@60efc46c0671, mode=live, public: 52/71 numeric, 22 honest-abstain/120; provider-reported $0.640718; report results/final/QA/run-20261114T201207093601Z.json.

STATUS F-QA (2026-11-14T21:18:45+00:00): 9a08558542b6454e9f97546b3dc2ed7e1b8743d5@9a08558542b6, mode=code, public: 8/8 numeric, 2 honest-abstain/13; provider-reported $0.000000; report results/final/QA/run-20261114T211819953240Z.json.

STATUS F-QA (2026-11-14T21:30:10+00:00): 56833570e6a7856f447c2051210f23cd5aeb436a@56833570e6a7, mode=code, public: 0/1 numeric, 0 honest-abstain/1; provider-reported $0.000000; report results/final/QA/run-20261114T213008865490Z.json.

STATUS F-QA (2026-11-14T21:30:19+00:00): afd48acc7e026de7d7fbc0e7332998f8432b5a24@afd48acc7e02, mode=code, public: 0/0 numeric, 4 honest-abstain/9; provider-reported $0.000000; report results/final/QA/run-20261114T213010120339Z.json.

STATUS F-QA (2026-11-14T21:37:51+00:00): main@9d244d220e8e, mode=live, holdout: 16/21 numeric, 4 honest-abstain/30; public: 52/71 numeric, 22 honest-abstain/120; unseen: 9/11 numeric, 0 honest-abstain/12; provider-reported $0.879994; report results/final/QA/run-20261114T212016694190Z.json.

RESULT F-QA (2026-11-14T21:39:28+00:00): PARTIAL — QA deliverables complete; committing blocked by filesystem sandbox.
- 22 runner tests passed; Python compiles; git diff --check passed. Public corpus: 120 questions; fixed-seed private holdout: 30 (20%); separately reserved real file: ifc_models__resbim-110-model, 12 end-only questions. Runner hash unchanged through generalisation evaluation.
- 16 reports / 555 question evaluations; 12 branch runs across 10 committed engine branches. Baseline main@60efc46c0671: 52/71 numeric. Final main@9d244d220e8e: public 52/71, question holdout 16/21, unseen-file 9/11 numeric; expected=null rows assess behaviour only. Private questions/values/answers/individual failures are withheld.
- Provider-reported session spend $1.520712; accounted $1.908472 including $0.387760 uncertain-call reserves; row cap $3. Unknown prices/over-budget requests blocked, so these are constrained benchmarks. Public branch failures include MEP count-to-length routing, null property/order counts, and version-comparison errors; see results/final/QA/summary.md and per-run top-15 reports.
- Branch final/qa; last commit aa436a771bd17c9f2eb2231dd61b0b5de9601e21 (original forced WIP). git add failed: cannot create /Users/akshatthapa/Workspace/junction/.git/worktrees/qa/index.lock: Operation not permitted. No new commit could be made.
- CROSS-FILE: none outside task ownership; only the explicitly requested shared F-QA handoff was appended. No engine, ingestion, UI, PDF, or shared data/artifact edits.
- NEEDS-AWAIS: none.
- NEEDS: integrator must stage scripts/judge_hard.py and results/final/QA/, force-add engine/tests/data/judge_hard.jsonl (ignored by the broad data/ rule), and commit with an F-QA: prefix. Do not stage the untracked shared symlinks. Re-run matrix/watch after later engine merges; upload-ingestion and raster numeric accuracy remain outside this engine-only test scope.
