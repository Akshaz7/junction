# F-RESEARCHDOC (docs; target 25 min)
Write docs/RESEARCH.md and a short "Research" section in README.md that links to it.
Inputs (read them; they are local notes, NEVER copy their file names or paths into the repo):
- /Users/akshatthapa/Workspace/junction/handoff/RESEARCH-DRAFT.md (55 verified entries + topic sections)
- results/final/ACC-VALUE/research.md, ACC-UNITS/, ACC-VECTOR/, ACC-IFC/, SCANACC2/ research.md and constants.json (on main)
Content: a top summary table (source, what it is, how we used it, first referenced date (from the draft), verdict), then sections by topic. For the 6 accuracy topics, fill "Implemented" and "Verified on our data" from the results files (real numbers only, cited by results/ path). Mark the vendor pages as non-peer-reviewed. The Swiss Dwellings citation is the Zenodo record, not the archilyse page. Do not cite ipmsc.org for dwelling-area rules.
PRIVACY (strict): no mention of handoff files, "meta prompt", briefs, people's names, who researched what, judges' documents, or any benchmark numbers from an internal benchmark run. Write as "we". No emojis. Plain, precise English.
README: add a "Research" section (5-8 lines) with links to the main sources + a link to docs/RESEARCH.md. Don't restructure the rest of the README.
Commit "F-RESEARCHDOC: ..."; append RESULT. Before committing, grep your diff for handoff|meta prompt|Ash|ACC-COMMON|benchmark-slices and remove any hits.

RESULT: PASS — ee6dc6e; added docs/RESEARCH.md with 55 sources and six evidence-backed implementation topics plus an eight-line README Research section; relative links, section counts, privacy grep, staged file scope and git diff --check passed; no internal benchmark scores or node_modules committed.
