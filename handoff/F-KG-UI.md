
## RESULT (F-KG-UI)
Graph tab on project page (Chats / Files / Graph / Overview). d3-force canvas, cluster view by default, double-click expand, search, kind/level/file filters, stats strip with "Check these" list, node panel (source crop, props, grouped connections with plain-words method + %, Show in drawing / Show in 3D / Ask about this), graph_path chain + "View in graph" in evidence card. Mock behind VITE_PROJECTS_MOCK, real API verified against kg-core db0c753 on AC20. tsc clean, vitest 501 pass, projects.spec graph test passes.
CROSS-FILE edits: project-page.tsx, project-viewer.tsx (open mode arg), lib/types.ts, evidence-card.tsx/css, project.css, projects-api.ts, package.json (d3-force).
NEEDS: graph_path should carry from_id/to_id (label resolution is fragile); stats.linked_pct/agree_pct are 0-100 percent (handled by asPercent).
Screenshots: results/final/KG-UI/*.png
