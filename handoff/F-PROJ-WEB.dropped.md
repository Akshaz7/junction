# F-PROJ-WEB (Codex) — Projects: the web screens

Worktree: /Users/akshatthapa/Workspace/wt/proj-web on branch final/proj-web (created by LEAD from main; artifacts/, data/, results/, logs/, .venv, web/node_modules symlinked).
Read handoff/FINAL-COMMON.md first.


Read handoff/F-PROJECTS-CONTRACT.md and build the web side against it exactly (the backend is built in parallel by F-PROJ-ENGINE; mock the API in tests; if the API is not up yet, use a local mock module behind the same functions in web/src/lib/api so switching is one line).
Screens (match the existing app exactly: look at overview-screen, library/data-screen, chat-screen, workspace-navigation; same type ramp, tokens, cards, tags, buttons; no emojis):
1. Navigation: a "Projects" entry. Projects list: name, number of files, demo tag, "New project".
2. New project: name + pick files from the library (reuse the existing document picker/search) or upload.
3. Project page: header (name, file count), "Ask about this project" button (opens chat with project_id), sheet index table: file, role (editable select), level (editable), source ("auto"/"set by you"); add/remove files.
4. Project overview panel: totals tiles (reuse Overview stat tiles), per-level table, "Sources agree" list (matches/differs tags reusing the evidence card's tag style), "Mistakes found" list (severity, title, text, "Show" button that opens the drawing/3D with the cited items highlighted — reuse how answer citations open the viewer), coverage list.
5. Chat inside a project: chat header shows the project name; @ picker limited to project files; no doc selected = whole project.
Tests: vitest for each component + one e2e spec web/e2e/projects.spec.ts (run via scripts/heavy.sh). tsc clean.
Owns: web/src/components/project-*.tsx/.css/.test.tsx (new), web/src/lib/api additions, router + navigation entries (CROSS-FILE small).
