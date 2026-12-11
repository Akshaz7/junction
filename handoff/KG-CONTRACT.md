# Knowledge graph contract v1 (LEAD 2026-11-15 00:35). Shared by KG-CORE, KG-MEP, KG-ANSWER, KG-EVAL, KG-UI.
Ash: Stoa builds a knowledge graph per project linking all files; that is how they connect, verify, see knock-on effects, and back answers with evidence. "Make it really good." Everything quantified: every link has method, confidence and evidence.
Builds on what exists: engine/projects/{combine,multidoc,overview,roles}.py (same building across formats, model wins, sheets cross-check), engine/mistakes, F-CHANGES revision compare, Awais's pipeline/pdf_mep.align/split_mep/ducts/terminals (read-only use).

## Data (engine/kg/, cached JSON at artifacts/projects/<project_id>/kg-<hash of doc set+mtimes>.json; rebuild on doc add/remove)
graph = {project_id, version:1, built_at, stats, nodes:[node], edges:[edge]}
node = {id:"<kind>:<doc_id or project>:<local id>", kind, label (plain English, no GUIDs), doc_ids:[...], level:str|null,
        props:{area_m2?, count?, width_m?, height_m?, system?, type?, material?, ...},
        source:{doc_id, page, item_id, bbox} | null, canonical: id|null (set on non-canonical members of a same_as cluster), degree}
kind ∈ project | doc | level | room | door | window | wall | slab | stair | column | duct | pipe | terminal | fixture | system | type | material | issue | change | sheet_ref
edge = {id, kind, from, to, method, confidence (0..1), evidence:{...}, doc_ids:[...]}
edge kind ∈ contains (doc→item, level→room) | on_level | in_room | hosted_by (door/window→wall) | bounds (wall→room) | serves (terminal→room) |
  connects (duct↔duct, pipe↔pipe) | part_of_system | same_as (item in doc A ≡ item in doc B) | revision_of (doc→doc) | changed (change→item) |
  references (sheet→sheet) | agrees | differs (value comparison between two nodes, evidence has both values + diff %) | flags (issue→item) | has_type | made_of
method ∈ ifc_relation | guid | tag_text | position (evidence: residual_m after alignment, alignment {T, residual, matches} ) | label_text | level_name | containment_geom | legend | revision_compare | rule (named rule) | model (only if a model call was used; label it)
confidence: from method + measured residual, calibrated by KG-EVAL numbers (write the table to DECISIONS.md). <0.6 = "estimate" (dashed in UI).
stats = {nodes, edges, by_kind:{}, linked_pct (100 × items with ≥1 same_as to another doc / items in docs that have a counterpart doc), agree_pct (100 × agrees/(agrees+differs)), unlinked:[node ids, top 50], issues}
`stats.linked_pct` and `stats.agree_pct` are percentages in the range 0–100 (not fractions), or null when their denominator is zero.

## API (server/projects_routes.py or new server/kg_routes.py)
GET /api/projects/{id}/graph?level=&kinds=&doc_id=&depth=cluster|full  -> graph (cluster: project, docs, levels, rooms, systems, issues + aggregated item counts per room as props.count_by_kind; full: all)
GET /api/projects/{id}/graph/node/{node_id} -> {node, neighbours:[{edge, node}], path_to_project:[ids]}
GET /api/projects/{id}/graph/stats -> stats
Build is code only (no model) and must finish < 30 s for the demo projects; larger -> build in background, return 202 + partial.

## Engine API
engine.kg.build(project_dict, root) -> graph ; engine.kg.load(project_id, root) -> graph|None ; engine.kg.neighbours(graph, node_id, kinds=None, depth=1)
engine.kg.impact(graph, node_id, change:{prop, value}) -> [{node, why_path:[edge ids], quantity_delta?}]   (KG-ANSWER)
Answers that use the graph add res["reasoning"]["graph_path"] = [{from_id, from_label, edge_kind, to_id, to_label, method, confidence}] and cite items per doc as today.
`from_id` and `to_id` are exact graph node IDs, preserving the source edge's from/to direction even when traversed backwards; the UI uses them to focus nodes in "View in graph".
