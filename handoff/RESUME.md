# RESUME — final stretch, paused 2026-11-14 ~22:25 (Ash offline: travelling home)

Live at pause: backend + web prod + staging on main (see RELEASE-QUEUE.md for the exact rev). Evidence card, skeleton loader, Codex board fixes, Awais rule-links + pdf3d are live.
Hard freeze Sun 15 Nov 07:00 Finland time.

## Workers (all paused at a WIP commit on their own branch; worktree /Users/akshatthapa/Workspace/wt/<name>, branch final/<name>)
Each brief handoff/F-<NAME>.md has its task, any RESULT, and a PAUSED block saying where it stopped.
Claude: F-MEP (mep), F-PROJ-ENGINE (proj-engine), F-PROJ-UI (proj-ui, refs screenshots in wt/proj-ui/results/final/PROJ-UI/refs), F-SCANSYM (scansym). F-MISTAKES done (final/mistakes e61c1b4, waiting to merge).
Codex: F-CHANGES, F-3D (done PARTIAL), F-SCALES, F-PERF, F-ORDER, F-ROBUST, F-QA, F-PROPS, F-E2E (needs -s danger-full-access for the browser), F-QA2, F-WALLAREA (barely started), F-EVIDENCE2 (not started).
Shared rules: handoff/FINAL-COMMON.md. Projects API: handoff/F-PROJECTS-CONTRACT.md.
Integrator queue + deploy state: handoff/RELEASE-QUEUE.md (release agent).

## Known facts for restart
- Codex commits: ALWAYS launch Codex with `-s danger-full-access`. Cause: the workspace-write sandbox keeps every `.git` path read-only even when passed via --add-dir, and a worktree's index/refs live in the main repo's .git/worktrees, so commits fail there. With danger-full-access workers commit on their own final/<name> branch (verified 00:00: F-MARKUP, F-FIX-QA committing).
- Standing rules from Ash: Awais does ALL PDF work; Awais branches (origin/awais/*) are reviewed, merged and deployed without asking; deploy after verification without asking; general code only (judges upload unseen complex files); no emojis; keep the type ramp; Projects UI built by a Claude agent.
- Queued: merge awais/shared-edits (65867f9) first, then final/mistakes, then wt/3d on top; rebuild 3D scene GLBs so the P-21 floating-window infill is visible on prod; investigate 7 sample200 items wrong since e-s200-z3 (doors 11011/13843, toilets 2609/site303/site644, saunas 41/7041) — they also fail at 5edf899.
- Founders' asks (tonight): complex/large buildings done correctly; 100% verifiable; quantified evidence (1% error is very bad); "impossible" challenge = wall surface area of every floor, inside and outside, openings cut out (F-WALLAREA). Ash may send a screenshot for it.
- main tree had an uncommitted change to pipeline/extrude.py from the release agent (GLB rebuild work, unverified); saved as handoff/paused-main-extrude.patch and left in place. Main = origin/main = prod 60efc46. Queue in RESUME.md 'Queued' (RELEASE-QUEUE.md may not exist: release was stopped).
- Web prod is also served at https://stoa-pro.vercel.app (project domain on Vercel project 'hologram', follows every prod deploy; added 14 Nov ~23:45 at Ash's request). Old hologram-khaki.vercel.app still works.
- Repo Akshaz7/junction made PRIVATE 15 Nov ~01:05 at Ash's request; make it PUBLIC again after judging (check if the 10:00 submission needs a public repo link first): gh repo edit Akshaz7/junction --visibility public --accept-visibility-change-consequences. Awais's fork Awais2805/junction is still public: asked him to make it private or delete it.
