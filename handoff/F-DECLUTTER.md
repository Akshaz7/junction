# F-DECLUTTER (web, small, URGENT, target 15 min). Read FINAL-COMMON.md for the rules only.
Stoa shows ONE pill under an answer: "Sources 3" (see /private/tmp/claude-501/-Users-akshatthapa-Workspace-junction-server/bb83e630-bcda-48d0-8000-9c87e8300b2a/images/150.png). Our answer footer has 7 things (doc chip, Sources, speaker, Export report, Visualise it, Take-off sheet, $cost; see images/151.png in the same folder). That's too cluttered.
Do: the footer row = [Sources N] pill (same as Stoa), then ONE small icon button "..." (more) that opens a Stoa-style menu with: Read aloud, Export report, Visualise it (3D), Take-off sheet. Remove the separate doc-name chip under the answer (the document is already shown in the composer chip and the viewer). Keep the cost, but quiet: show it as a tiny grey "$0.0058" inside the How we know card footer (judges care about cost); not in the main row. Every action stays reachable and keeps working (keyboard + aria-labels). Mobile same.
Stoa tokens only. tsc + vitest (update tests that look for the old buttons). Playwright screenshot. Commit "F-DECLUTTER: ..."; append RESULT with the screenshot path.

## LEAD 03:38 CHANGE (product owner): footer = [Sources N] + [Visualise it] ONLY
Two visible buttons: the Sources pill and the Visualise it button, nothing else. Put Read aloud, Export report and Take-off sheet in a small "..." menu, or remove them from the footer (keep them reachable somewhere sensible, e.g. the "..." menu). No doc chip. The cost goes into the How we know card footer, as before.

RESULT: F-DECLUTTER (2026-11-15 03:41 EET): PASS — LEAD 03:38 CHANGE implemented.
- Footer shows only Sources N + Visualise it. Removed document chips; Read aloud, Export report, Take-off sheet/CSV and native Show on table stay in the More answer actions menu beside Show thought process. Cost is tiny grey text inside How we know, including legacy answers.
- TypeScript PASS; targeted Vitest 43 passed, 2 pre-existing skipped; Playwright 3/3 passed (1440px, 390px, legacy/CSV), including keyboard/Escape, export focus return, citations and Visualise callbacks. Screenshots use generated-for-demo fixtures; no live model/API validation claimed.
- Branch final/declutter; commit 65a7eee (F-DECLUTTER: keep answer footer to sources and visualise). No node_modules staged or committed.
- Screenshots: /Users/akshatthapa/Workspace/wt/declutter/results/final/DECLUTTER/footer-1440.png; footer-390.png; menu-1440.png; menu-390.png (all in the same directory).
- CROSS-FILE: none outside web/ implementation and own results/final/DECLUTTER/ artifacts.
- NEEDS: Integrator merge final/declutter.
