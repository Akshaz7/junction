# F-PROJ-UI (Claude) — design and build the Projects screens: very clean, very simple

Worktree: /Users/akshatthapa/Workspace/wt/proj-ui on branch final/proj-ui. Read handoff/FINAL-COMMON.md and handoff/F-PROJECTS-CONTRACT.md first (absolute dir /Users/akshatthapa/Workspace/junction/handoff/).

You are the single owner of the Projects web UI (design AND code). Ash wants it "very clean and very simple". He will send reference screenshots: the LEAD will forward them to you as messages with image paths — when they arrive, Read the images and follow them closely (layout, density, hierarchy), re-skinned in OUR app's tokens and type ramp. Until then, start from the existing app: study web/src/components/overview-screen.*, data-screen.*, chat-screen.*, workspace-navigation.*, evidence-card.*, web/src/styles/tokens.css and app.css, and Stoa-like restraint. No emojis, no new fonts, no gradients, no decorative icons; existing lucide icons only where the app already uses them.

Screens (backend built in parallel by F-PROJ-ENGINE to the contract; build web/src/lib/projects-api.ts with the exact contract functions and a mock implementation selected by a single flag so the UI works before the API exists):
1. Navigation entry "Projects". Projects list: name, file count, last updated, "demo" tag; "New project".
2. New project: one field (name) + add files: from the library (reuse the existing document picker/search) or upload ANY accepted file (PNG/JPG, IFC, DXF/DWG, PDF, text — reuse the existing upload flow and its accepted types/limits). Files show ingest status until ready.
3. Project page: header (name, N files, "Ask about this project"), a quiet sheet index (file, type, role select, level field, "auto"/"set by you"), add/remove files.
4. Project overview: totals tiles (reuse Overview's stat tiles), per-level table, "Sources agree" (matches/differs tags in the evidence card's tag style), "Mistakes found" (severity, title, one line, "Show" opens the viewer with the cited items highlighted the same way answer citations do), coverage.
5. Chat inside a project: project name in the chat header, @ picker limited to the project's files, nothing selected = whole project.
Empty, loading (skeleton like the chat's answer-skeleton) and error states for every screen. Phone width works (16 px gutters, no horizontal scroll).
Quality bar: take Playwright screenshots of every screen (desktop 1400x1000 and phone 390x844) into results/final/PROJ-UI/ via scripts/heavy.sh, look at them, and iterate until they look calm and obvious. Tests: vitest per component; web/e2e/projects.spec.ts. tsc clean.
Owns: web/src/components/project-*.{tsx,css,test.tsx} (new), web/src/lib/projects-api.ts (new), small router/navigation/chat-screen hooks (CROSS-FILE, minimal).

## Ash's reference screenshots (arrived) — Read these images first
/Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/refs/117.png  (Claude.ai Projects list)
/Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/refs/118.png  (Claude.ai single project page)
/Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/refs/119.png  (Pemblo "Team overview")
(Do NOT commit the refs folder — delete it from the branch before your last commit or add it to .git/info/exclude.)
What to take from them, adapted to our light theme / tokens:
- Projects list (117): big page title, small pill tabs, search + sort icons and one "New project" button on the right; a 2-column grid of quiet rounded cards (icon tile, name, "19 hours ago"), nothing else.
- Project page (118): breadcrumb "Projects / <name>", large title + one muted meta line; the main column starts with the ask box (our composer, scoped to the project) and below it a simple list of the project's chats with relative times (tabs "Chats" / "Activity"); a RIGHT column of stacked quiet panels with a title, one-line description and a "+" — for us: "Files" (the project's files with role/level, add/upload, empty state "Add plans, models, scans or PDFs for this building"), "Overview" (totals + per-level), "Sources agree", "Mistakes found".
- Overview style (119): large title, section headings, a dashed-border empty state, a "Quick actions" bar with two outlined buttons, an "Activities" column of title + date rows separated by hairlines.
Overall: lots of whitespace, hairline separators, muted secondary text, one primary button per screen.
/Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/refs/120.png  (Claude.ai chat INSIDE a project)
- Chat inside a project (120): breadcrumb "<project> / <chat title>" at the top; the normal chat in the middle; a RIGHT panel "Project content": project name card, then "Content" as a 2-column grid of file tiles (thumbnail of the drawing/scan/model, or name + type tag like "IFC", "PNG", "DXF", "PDF"); clicking a tile opens that file in our viewer. Toggle the panel with a small icon button next to Share.

RESULT F-PROJ-UI (23:06): PASS
- Projects list, new project, project page (ask box, chats/files/overview tabs, right-hand panels), overview, chat-in-project with Project content panel; empty/loading/error states. tsc clean; vitest 469 passed (project tests 16); Playwright web/e2e/projects.spec.ts 11/11 (desktop + phone, no horizontal scroll).
- Screenshots: /Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/shots/ (desktop 1400x1000, phone 390x844). Refs not committed.
- Branch final/proj-ui, last commit 8b3cc9d
- CROSS-FILE: web/src/App.tsx, chat-screen.tsx, workspace-navigation.tsx, lib/api.ts, lib/router.ts, e2e/shell.spec.ts, playwright.config.ts
- NEEDS: run Playwright with PW_PORT=<free port>; 5173 is often another worker's dev server. Backend contract used via projects-api.ts (mock flag).

RESULT F-PROJ-UI Files-tab-as-explorer (00:00): PASS
- Project Files tab is now the Data screen explorer: Folders card (All Files + roles with counts), Files card with the same rows, in-place viewer (2D/3D, Compare, maximize, close), Upload + Add from library in the header. Role/level edit is in the row ellipsis menu and the viewer ("Type and level"). Long names truncate with full-name tooltip.
- Shared components in web/src/components/file-explorer.tsx (FolderItem, ExplorerBrowser, FileRow, DocumentDetail + helpers); data-screen.tsx uses them, so the mirror-shell restyle is inherited.
- tsc clean; vitest 494 passed; Playwright projects.spec 11/11 (PW_PORT=5193). Screenshots 1280x800 against real API with seeded demo projects: /Users/akshatthapa/Workspace/wt/proj-ui/results/final/PROJ-UI/shots/files-{all,folder,menu,edit,viewer,viewer-phone}.png
- Branch final/proj-ui, commit: a349f02
- CROSS-FILE: web/src/components/data-screen.tsx, data-screen.css (extraction + ellipsis on names), plus earlier: App.tsx, chat-screen.tsx, workspace-navigation.tsx, lib/api.ts, lib/router.ts, e2e/shell.spec.ts, playwright.config.ts
- NEEDS: merge may conflict with final/mirror-shell in data-screen.tsx/css; resolve by keeping its restyle and the file-explorer imports.
