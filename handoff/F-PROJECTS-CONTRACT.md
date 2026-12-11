# Projects contract (shared by F-PROJ-ENGINE, F-PROJ-WEB, F-MISTAKES). v1, LEAD 2026-11-14 22:00.

A Project = a saved workspace holding many documents of ONE building site, of ANY type the app accepts: IFC models, PNG/JPG images and scans, DXF/DWG drawings, PDFs, text/spec files, schedules, revisions, photos. Files can be added from the library or uploaded straight into the project (reuse the existing upload + ingest pipeline; a file uploaded into a project is ingested exactly like a library upload and then attached). Questions asked inside a project use all its documents (or the ones the user picks) and answers combine them, citing each source.

## Data (Postgres; follow the existing migration style in server/)
projects(id uuid pk, name text, created_at timestamptz, demo bool default false)
project_docs(project_id uuid fk, doc_id text, role text, level text null, role_source text ('auto'|'user'), added_at timestamptz, pk(project_id, doc_id))
chats gets nullable project_id.

role ∈ model | plan | section | elevation | detail | schedule | scan | photo | spec | revision | other
level: free text storey name ("Erdgeschoss", "Level 2", "Basement") or null.

## API (JSON; prefix /api)
GET    /projects                      -> {projects:[{id,name,doc_count,created_at,demo}]}
POST   /projects {name, doc_ids?:[]}  -> project (below); roles auto-classified on add
GET    /projects/{id}                 -> project
PATCH  /projects/{id} {name}
DELETE /projects/{id}                 (demo projects cannot be deleted -> 409)
POST   /projects/{id}/docs {doc_ids:[...]}         -> project
POST   /projects/{id}/upload (multipart, any accepted format; same limits as the library upload) -> {doc_id, project} (ingest runs as today; doc shows status until ready)
PATCH  /projects/{id}/docs/{doc_id} {role?, level?} -> project (role_source becomes 'user')
DELETE /projects/{id}/docs/{doc_id}               -> project
GET    /projects/{id}/overview        -> overview (below); may take seconds: cache by (project id, doc set, doc mtimes)
Chats: POST /chats accepts optional project_id; a message in a project chat with no explicit doc selection uses ALL the project's doc_ids. The chat response/answer object is unchanged (citations already carry doc_id).

project = {id, name, demo, created_at, docs:[{doc_id, title, kind, formats, role, level, role_source, thumb_url?}]}

overview = {
  project_id,
  totals: {storeys: n|null, rooms: n|null, doors: n|null, windows: n|null, floor_area_m2: x|null},
  levels: [{level, rooms, doors, windows, floor_area_m2, sources:[doc_id]}],          // one row per storey across all docs
  agreements: [{what:"doors on Erdgeschoss", values:[{doc_id, value}], status:"matches"|"differs", item_ids_by_doc:{doc_id:[...]}}],
  mistakes: [mistake],                                                               // from engine.mistakes (F-MISTAKES)
  coverage: [{doc_id, role, level, contributes:"rooms, doors, windows" , confidence_label}]
}

mistake = {id, severity:"high"|"medium"|"low", title:"Printed area differs from drawn area", text:"Kitchen is labelled 15.0 m² but its outline measures 13.2 m² (12% less).", doc_ids:[...], item_ids:[...], evidence:{kind:"area_mismatch"|"count_mismatch"|"clash"|"duplicate"|"missing_property"|"schedule_mismatch"|..., values:{...}}, check:"what a person should look at"}

Engine entry points (Python):
engine.projects.classify(doc) -> {role, level, confidence}
engine.projects.overview(project_dict, root) -> overview
engine.mistakes.find(doc_ids, root) -> [mistake]   (per doc + across docs)
PDF docs: classify via hook `pipeline.pdf_sheet.classify(doc_id, root) -> {role, level} | None` if that module exists (Awais owns it); otherwise fall back to title text heuristics.

## Demo project (seeded, demo=true): "AC20 Institute (demo project)"
AC20 IFC model + every other document in the library that belongs to the same building (search titles/ids for ac20 / fzk / institute), + nothing invented. If only the model exists, still seed it and add a second real building project from the dataset that HAS several sheets (e.g. a cubicasa5k building with multiple floors is not available; look in data/ for multi-sheet sets: opening_design, swiss_dwellings, ifc_models with plan PDFs like kit-fzk-haus). Label seeded projects "demo".
