# F-THINKING (web, small, URGENT, target 15 min). Read FINAL-COMMON.md for the rules only.
Match Stoa's "thinking" row exactly. Reference screenshot: /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/images/149.png
While the agent works, Stoa shows ONE row: a round black 24 px Stoa logo mark (white mark on a black circle), then the live status text in their style. For example "Searching: EI 60 stair core", with the first word darker and the rest grey, a subtle left-to-right shimmer over the text, and a small ">" chevron that expands the steps. Ours currently shows an "S" letter avatar and a different status row (see /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/images/148.png, "Show thought process").
Do it:
1. Find the chat thinking/status component (web/src/components/chat-screen.tsx and related; grep for "thought process", "thinking", the status SSE events). Replace the "S" avatar with the Stoa logo mark from /brand/stoa-logo.svg (already used in the rail; a git-ignored file deployed with the web build). If that file is missing at runtime, render the same inline SVG mark the rail uses.
2. The status row shows the current SSE status/trace text as "<Verb>: <detail>" (e.g. "Reading: drawing page 1", "Counting: doors", "Searching: <query>"), with the shimmer and the chevron toggling the existing step list. After the answer arrives, it collapses to the existing "Show thought process" with the same logo.
3. Stoa tokens only: no new fonts or colours. Respect prefers-reduced-motion (no shimmer).
tsc + vitest; Playwright screenshot of the thinking state (local make dev with the stub or fake engine). Commit "F-THINKING: ..."; append RESULT with the screenshot path.

RESULT: F-THINKING (2026-11-15 03:40 EET): PASS
- One 24 px logo row with darker verb, grey detail, left-to-right shimmer and expandable steps; current SSE/WS statuses and traces update it. Completed answers show collapsed Show thought process with the same logo. Missing brand asset uses an inline SVG; reduced motion disables shimmer.
- Validation: tsc PASS; focused Vitest 21 passed, 2 existing skips across 5 files; Playwright 1 passed with a controllable local SSE stub (generated for demo), covering desktop/mobile, missing logo, reduced motion and completion.
- Screenshots: /Users/akshatthapa/Workspace/wt/thinking/results/final/THINKING/thinking.png and /Users/akshatthapa/Workspace/wt/thinking/results/final/THINKING/thinking-mobile-fallback.png
- Branch: final/thinking; commit: ebf9895fb816bdd952219ef1b992c00af39904a0
- CROSS-FILE: none outside web/ and results/final/THINKING/; this requested handoff append only.
- NEEDS-AWAIS: none.
- NEEDS: integrator merge; retain existing deployment provisioning of git-ignored /brand/stoa-logo.svg. No node_modules or brand files committed.
