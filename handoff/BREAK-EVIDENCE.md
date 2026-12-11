# BREAK-EVIDENCE: is every proof actually true? (API + one browser)
For ~25 answers across doc types, verify the PROOF, not just the number:
- Numbered boxes: does each cited bbox actually sit on the right element on the page image (crop the page image at the bbox and look)? Count of boxes == stated count?
- "How we know" + "Show calculation": do sums/formulas add up exactly to the headline? Do per-element tables sum to the total? Are claims marked Verified really matched in source text?
- 3D: GET /api/docs/<doc>/scene; do the highlighted item ids exist in the scene; do they correspond to the cited 2D items?
- Wall card numbers: net = gross - openings, no negatives; IFC walls consistent with the wall-area answer table.
- Confidence labels: is anything labelled Verified that is actually an estimate? Any number with no source?
Write a verdict per answer to wt/break/evidence/verdicts.csv.

FINDING 1 [P1] IFC wall-area proof silently loses 116/121 wall boxes and highlights 283 nonexistent scene items
- Repro: live doc `ifc_bench__ac20-arc`; chat `b1c54ad3-2fa8-4d6a-941b-b74811036a95`; ask exactly `What is the total wall area?` (also `What is the net wall area excluding openings?`). Open numbered evidence / Visualise it.
- Expected vs got: answer says **Both wall faces: 4,880.46 m² net area**, based on 121 walls. Calculation has 121 per-wall rows and correct sum, but `evidence.boxes` has only 17 boxes (5 walls + 12 windows), all page 1, labels starting at 284; the other 116 wall boxes are absent. Scene highlight list has 687 unique ids: 121 walls + 206 windows + 77 doors + 283 ids absent from live scene manifest. Cites 6 includes all 283 openings as page 1 despite four occupied storeys. A judge cannot follow the full wall take-off from numbered 2D proof or glow all cited items.
- Evidence: `/Users/akshatthapa/Workspace/wt/break/evidence/answers/q04.json`, `answers/q05.json`, `assets/ac20-scene.json`; browser text `screenshots/ac20-dom.txt`. Counts independently computed from live answer/scene JSON. Baseline wall-count answer q03 has all 121 wall boxes, so coordinates do exist.
- Suspected area: engine wall-surface evidence construction / box resolution limit (283 unresolved opening ids consume the first 300 candidates, leaving 17 placed boxes); IFC opening ids excluded from published scene.

FINDING 2 [P0] Largest-bedroom calculation asserts round(184.92, 2) = 22.38
- Repro: doc `swiss_dwellings__site1000-bldg2082-floor9385`, chat `915-CHECK-CHAT-ID-BELOW` (exact id recorded below), exact question `What is the area of the largest bedroom?`; open Show calculation.
- Expected vs got: headline correctly reads **The largest bedroom (Zimmer) measures 22.38 m²**, but proof uses formula `total = Σ(source quantities)`, sums all 12 bedrooms to 184.92, then its result step literally has `expr: round(184.92, 2)`, `value: 22.38`. Expected max(22.38,18.21,...)=22.38. The API itself flags `status: incomplete`, `issues: ["result: operands do not reproduce the recorded value."]`. This is a false arithmetic statement in the user-visible proof, not a rounding tolerance issue.
- Evidence: `/Users/akshatthapa/Workspace/wt/break/evidence/answers/q12.json` (`reasoning.calc.steps` ids sum/result); cropped source labels `/Users/akshatthapa/Workspace/wt/break/evidence/screenshots/q12-crops.png`.
- Suspected area: generic evidence calc builder assumes sum for maximum/minimum answers; engine reasoning/evidence enrichment.
- Exact FINDING 2 chat id: `c93e2330-12bc-47ca-b3c0-bc7a513b6078` (replaces placeholder above).

FINDING 3 [P0] Apartment area includes 48.25 m² of shared/unassigned rooms and falsely says no apartment split exists
- Repro: doc `swiss_dwellings__site1000-bldg2082-floor9385`, chat `c93e2330-12bc-47ca-b3c0-bc7a513b6078`, exact question `What is the total area of the apartments?`.
- Expected vs got: answer **The apartments total about 341.4 m² across 31 rooms (outdoor spaces left out)** and **The drawing does not split this total by apartment**. Of its 31 calculation rows, live plan-map marks `room-45` Treppenhaus 5.86 m², `room-46` Reduit 31.05 m² and `room-47` Korridor 11.34 m² as `unit_membership_method: unassigned`, with no unit_item_id. These 48.25 m² are outside the identified apartment members. Using its own remaining operands gives 293.174266 m², not 341.424266. Plan map explicitly assigns remaining rooms to `other-1`/A, `other-2`/B, `other-3`/C, `other-4`/D, so the refusal to split is also unsupported. Unit polygon geometry totals 297.008735 m² (a different, explicitly geometric basis).
- Evidence: `/Users/akshatthapa/Workspace/wt/break/evidence/answers/q11.json`, `assets/swiss-planmap.json`, `screenshots/apartment-shared-areas.png`. Row subtotals by membership: A=80.331932, B=80.821359, C=60.21261, D=71.808365, unassigned=48.25 m².
- Suspected area: apartment-area solver uses all indoor rooms instead of unit membership; stale abstention text ignores unit_membership_version=1.
