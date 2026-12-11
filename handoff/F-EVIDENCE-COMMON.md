# Evidence workstream (Ash, ~00:05): "show the background process" — every number with proof

Founders: on building sites a 1% error on a multi-million project is millions. Evidence must be QUANTIFIED, and they want to SEE the background process: how we measured, which formula, which inputs, from where in the file, and how sure. "Anything we do has to have evidence and proof behind it, on our formulas, whatever we did."
Base: branch final/evbase = main + F-EVIDENCE2 (reasoning.margin {value,unit,pct,why,sources}, based_on, arithmetic terms; engine/reasoning_parts/margin.py, confidence.py; web evidence-card shows them). Also read F-EVFIX (handoff/F-EVFIX.md, branch final/evfix, in progress): the card must never contradict the answer.
Shared output schema (all workers write to it; engine first, UI later):
res["reasoning"]["calc"] = {
  "formula": "net area = Σ(room outline areas) − Σ(excluded)",      # plain words + symbols
  "steps": [ {"id": "s1", "label": "Scale", "expr": "0.9 m / 31.0 px", "value": 0.02903, "unit": "m/px",
              "inputs": [ {"name": "door 3 width", "value": 31.0, "unit": "px", "source": {"doc_id", "page", "item_id", "bbox"} } ], "note": "median of 9 doors" }, ... ],
  "rows": [ {"item_id", "label", "values": {"area_m2": 16.5, ...}, "source": {...}} ],   # per-element table, all rows (UI pages them)
  "result": {"value", "unit", "rounded_as": "1 decimal"},
  "checks": [ {"method": "printed label", "value": 16.4, "agrees": true, "diff_pct": 0.6} ],
  "margin": <same as reasoning.margin>
}
Invariants (unit-tested): Σ rows reconciles with result (or the step that excludes rows says why); every input has a resolvable source; units convert explicitly (no hidden factors); every number shown in the headline appears in calc.result; no model-invented numbers (model outputs appear as inputs labelled with the model step, never as formulas).
Coordinate through this file: append a line "CHANGED SCHEMA: ..." at the end if you must extend it.

CHANGED SCHEMA: F-EVMETHOD (final/evmethod, 51dc751) adds optional calc.method.scales[] (per-doc/page selection with id/label/why_chosen/alternatives), calc.method.selections[] for project source choices, calc.scope {sources,filters}, rows.methods[]/classification, and calc.status="source-only" for text evidence without numeric aggregation. Existing calc fields are retained. Arithmetic operations additionally support abs, median, polygon_perimeter and shoelace. load_doc applies scale_policy.choose before solving and retains page_scales plus Item.scale_adjustment for original-to-selected operands; EVINT should use those for scan traces.
