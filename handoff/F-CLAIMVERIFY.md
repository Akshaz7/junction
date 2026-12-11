# F-CLAIMVERIFY (engine; URGENT; 20 min)
Live on prod: "what is this file?" on cubicasa5k__colorful-12200 says "0 of 6 claims verified by source text, 4 read only, 2 inferred". The labels ET, OH, KPH and "ranskalainen parveke" ARE printed on the drawing, so they should be VERIFIED. engine/descriptive_claims.py (main 69a3e9c) is not matching them to the source text. Fix it generally:
- Evidence sources to match against: OCR / raster text (artifacts/<doc>/rtext-*.json, text.json, text-*.json), plan-map room labels/names (planmap-*.json items with label/name/text), title-block fields, DXF/PDF text layers, IFC names.
- A claim is "verified" when every label or term it quotes is found in the source text (case/diacritic-insensitive, fuzzy on OCR splits e.g. "ranskalai nen"), with the evidence item's bbox attached. "read_only" = it comes from the model's read but no source text is found; "inferred" = an interpretation (e.g. "studio apartment").
- The confidence card must then read e.g. "4 of 6 claims verified by source text".
- Also make the card list the claims (status chip + short text), not "Found 9 walls and 5 rooms..." (check what the web expects: calc.kind == "claims").
Test on colorful-12200, colorful-11397, 1 Swiss DXF and 1 IFC with MODELS_FAKE where possible, plus one live call on colorful-12200 (cost under $0.02). sample200 fake: 0 correct-to-wrong. Commit "F-CLAIMVERIFY: ..."; append RESULT with the before/after card text.

RESULT F-CLAIMVERIFY (2026-11-15T04:12:59+02:00): PASS
- Fixed general source-text matching across OCR/raster sidecars, plan-map labels/names/text, title-block fields, DXF/PDF text layers and IFC names. Exact short labels; case/diacritic-insensitive phrases and spatial OCR-split matching. Bounded rotated room-crop OCR recovers missing printed labels; evidence boxes and clickable citations attached.
- Before/after, paired six-claim audit on colorful-12200: "0 of 6 claims verified by source text, 4 read only, 2 inferred." -> "4 of 6 claims verified by source text, 0 read only, 2 inferred." calc.kind=claims; claim status/text replaces legacy inventory steps and quantity summaries.
- Validation: 62 targeted tests passed. Real-source fake audits: colorful-12200 4/6 verified (2 inferred), colorful-11397 4/4, Swiss site1000-bldg2082-floor9385 DXF 4/4, reserved random IFC ifc_models__resbim-160-model (seed 817, opened only at final validation) 3/3.
- One uncached live explain_claims call on colorful-12200: 4/6 verified, 2 inferred, cost $0.007626, below $0.02. Representative six-claim input; this validates the audit, not end-to-end description generation.
- sample200 MODELS_FAKE paired engine runs: 149/200 correct before and after; 0 outcome changes; 0 correct-to-wrong; $0. Reports: results/final/F-CLAIMVERIFY/.
- Branch final/claimverify; commit b030901 (F-CLAIMVERIFY: verify descriptive labels against source text and boxes). No node_modules staged or committed.
- CROSS-FILE: none (engine code/tests and own results only; this authorized handoff append).
- NEEDS-AWAIS: none.
- NEEDS: Integrator merge b030901 and deploy the backend; existing web claims renderer already supports this payload.
