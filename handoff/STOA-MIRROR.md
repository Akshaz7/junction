# STOA-MIRROR: Stoa desktop tour vs our app (read-only mapping)

Scope: desktop tour only, design space 1280x800 (frames are 2560x1600 = 2x). All px below are design px. Frame ids refer to `refs/stoa-hero/desktop-frames/fNNNN_*.png`. Nothing under `refs/stoa-hero/source/` was read for this file. Existing notes (`01-design-tokens-and-shell.md`, `02-phase-map.md`, `03-build-guide.md`) were checked against the frames and every value I spot-checked held (rail geometry, panel geometry, wipe stops, label strings). Where this file repeats a number it is because I confirmed it in a frame.

Coverage: 280 frame files. 0 skipped. All 280 were reviewed as 12-per-sheet montages (24 sheets); 10 key frames were also reviewed at full resolution (f0025, 0045, 0075, 0100, 0134, 0167, 0183, 0212, 0236, 0272) plus two rail crops. Frames inside a phase are near-identical except for the transitions listed below, so full-res review of one frame per phase plus the boundary frames is enough. Not captured: our own Chat empty / typing / thinking states (no screenshots existed; gaps for those are from code-level knowledge of the tour, marked "unverified in ours").

---

## 1. Shell (always on screen)

| Element | Stoa (design px) | Evidence |
|---|---|---|
| Root | solid `#011e01` (forest-950), full 1280x800 | every frame |
| Rail | `left 0, top 0, w 64, h 800`, no divider line | f0025 |
| Logo | the mark only (two-stroke "S" glyph), 30x30 at `top 29, left 17`. No wordmark text, no "Pro" | f0025 rail crop |
| Project mark | `top 85, left 9, 40x40`, rounded square project photo, org badge ("C") offset at its bottom-right | rail crop |
| Nav items | 8 buttons, each 40x40 at `left 12`, radius 12, `top = 152 + i*48` (152, 200, 248, 296, 344, 392, 440, 488). Icon 20px, stroke 2, white | rail crop |
| Nav order | house (Overview), bot-message-square (Chat), git-compare (Compare documents), inbox (Changes), library (Library), database (Data), wrench (Tools), ellipsis (More) | rail crop |
| Active item | bg `rgb(255 255 255 / .16)`, no outline, transition `background-color .25s ease`; press = `scale(.94)` `.18s ease` + 52px ripple | f0005 (Changes to Data move), f0055/f0058 (Chat press), f0168/f0171 (Changes press) |
| Avatar | `top 744, left 12`, 40x40 radius 12, `bg white/30`, "AK" 13px semibold white | f0025 |
| Content panel | `left 64, top 6, w 1210, h 788`, radius 12, bg `#fdfdfd`, overflow hidden. 6 px of forest shows above, below and right | f0025 |
| Page header | h1 at `top 17, left 24`: 22/30 bold, -0.02em, `#1a1a1a`. Right cluster at `top 16, right 24`. No subtitle, no breadcrumb except Data | f0025, f0172 |
| Cards | `bg #fff`, radius 12, shadow `0 0 0 1px #0000000d, 0 1px 2px #0000000a, 0 6px 16px -8px #00000014`; no visible hard border | all |
| Footer | none. Nothing under the cards (cards end at y 764, panel at 794) | f0025 |

Type: Inter. h1 22/30 bold; card titles 14/20 semibold (`text-h4`); body 14/20; body-sm 13/18; caption 12/16 muted `#666`.

---

## 2. Screen states

Timeline: loop 26.7 s, desktop phases 18, 0..17. Frame ranges from `02-phase-map.md` confirmed in the montages (phase boundaries f0000, 0005, 0011, 0026, 0030, 0055, 0059, 0082, 0085, 0112, 0135, 0139, 0168, 0172, 0184, 0188, 0213, 0217, 0237).

### 2.1 Data list (phase 1, f0011 to f0025)
- Header: "Data" h1 at 24/17; chevron-right 16px (mr 7, ml 10); pill "Documents" h 32, bg `#0000000d`, folder icon + label semibold + chevron-down. Upload button top 16 right 24: dark `#1a1a1a` pill, white upload icon + "Upload", h 40.
- Folder card: `left 24, top 64, 343x700`. "Folders" at 16/20 (14 semibold); folder-plus icon at `left 265, top 22`; search icon at `left 303, top 22`. "All Files" row `left 12, top 60, 308x40`, radius 12, bg selected `#0000000f`, layers icon, count "184" at right in caption. Tree rows start `top 100`, 30 px each, folder rows chevron + folder icon + name + count; file rows indented (pl 46) with file-text icon.
- Resize handle between cards: `left 369, top 404, 4x20`, muted 50%.
- Files card: `left 375, top 64, 811x700`. Title "Architecture" at 16/12 (14 semibold). "Files (10)" 13px semibold muted at `top 60, left 16`. Rows are 50 px tall, step 53.5, from top 114: checkbox 16px (border `#a1a1a1`, r4), file-type tile, name 14 semibold, meta caption "1.2 MB · 02/11/2026", versions (history icon + "3 versions") at right, ellipsis at far right.
- Transition in: scene fades `opacity .3s ease` from the blank panel (f0010 blank to f0011 populated, over ~3 frames).

### 2.2 Data, file open with viewer (phases 2 and 3, f0026 to f0054)
- Phase 2 (f0026 to f0029): row 0 pressed. Ripple 52px grey 35% at about (711,184); row bg to `#1a1a1a` at 6% over `.2s`.
- Phase 3 (f0030 to f0054): viewer rises over the files card only (folder card stays). Motion = `opacity .35s ease` + `translateY(16px) to 0` over `.55s cubic-bezier(.22,1.12,.36,1)` (slight overshoot). Tree row 0 gets a selected pill (308 wide, radius 10, `left 12`) and turns bold in `.3s`.
- Viewer header 69 px, border-bottom: file-text 24px at `24/22`; name at `56/16` 14 semibold; path "/Drawings/Architecture" caption at `56/37`; right: "Compare" chip (h 28, bg well, git-compare icon) `right 100, top 20`; maximize-2 `right 70, top 26`; x `right 32, top 26`. No 2D/3D toggle.
- Toolbar 45 px, border-bottom, px 18: chevron-left, page box "1" (36x32, bg well), "/ 1", chevron-right; spacer; icons search, scan-text, pen-line, download (gap 22); 1px divider (mx 18); minus, "65%" (w 42), plus.
- Canvas: `m-3`, well bg (`#0000000d`), 1px border, radius 8, the sheet fills the height (`calc(100% - 20px)`, aspect 2384/1684, white, card shadow). Nothing below the canvas: no caption, no licence text, no buttons.

### 2.3 Chat empty (phase 5, f0059 to f0081, before the first character)
- Column centred: `left 221, w 768`. Greeting "Where shall we start?" 27.2/34 medium, centred, `top 268`. Four starter cards in a row at `top 326, left 267`, gap 12, each 160x96, card radius + shadow; icon 20px at 16/16, label body-medium at `16/60`: "Draft claim", "Meeting prep", "Plan work phase", "Review contract".
- Top right (`top 16, right 24, gap 8`): "New", "History", "Share" (icon + label buttons); New and Share at 50% opacity.
- Composer: `top 642, h 102`, radius 14, white, card shadow. Placeholder "Ask anything. Type @ to include a document" 15/24 muted at `left/right 26, top 20`. Controls: plus in 32px circle (bg well) `left 12, top 60`; mic 16px `right 58, top 68`; send 32px circle `right 8, top 60`, arrow-up, bg `#a1a1a1` when empty.
- Disclaimer at `top 756`, centred caption muted: "AI can make mistakes. Verify important information."
- Transition in: Data fades out and Chat fades in, `.3s` each, on f0059 (nav highlight already moved on f0055 to f0058).

### 2.4 Chat typing (phase 5 continued, f0065 to f0081)
- 1 char per 30 ms of "What rating do the stair core doors need?" (41 chars, about 1.2 s). Text 15/24 `#1a1a1a`, caret 1x18 dark bar (no blink). Send button turns `#1a1a1a` on first char (`.2s`). Greeting and cards stay.

### 2.5 Chat thinking (phase 7, f0085 to f0111)
- Phase 6 (f0082 to f0084): send pressed, scale .94 + ripple at (1029,724).
- Phase 7: greeting and cards fade out `.3s`. The question bubble rises (opacity `.35s`, translateY 16 to 0 `.5s` settle-wide): right aligned, `top 64`, max-w 85%, radius `12 12 6 12`, bg `#e5e5e5`, p 16, 15/24 medium. Composer resets to placeholder, send greys. New and Share go to 100%.
- Thinking row at `top 138`: 24px `#1a1a1a` circle with the Stoa mark at left -36, then shimmering text (per-glyph colour wave, 60 ms stagger) and a chevron-right. Text steps: "Stoa is thinking..." then at +700 ms "Exploring document: Fire strategy.pdf" then at +1700 ms "Searching: EI 60 stair core".

### 2.6 Chat answer (phase 8, f0112 to f0134)
- Thinking row fades out, answer block fades in `.3s` at `top 136`: caption "Show thought process" with chevron-right 12px; bold lead sentence with a numbered citation chip; heading "Where it is set out"; numbered list with the document name as a 24px-high outlined chip (file icon + "Specification.pdf") and bullets, each ending in a citation chip (20x20, radius 6, caption semibold, bg `#0000000d`); "Sources 3" pill (h 30, 1px border, radius 8, file icon, count in an 18px grey badge) at mt 16.
- Phase 9 (f0135 to f0138): citation 2 pressed, ripple on chip, both instances of chip 2 invert to dark (`.2s`).

### 2.7 Chat answer + source panel with highlight (phase 10, f0139 to f0167)
- Column slides left: translateX 197 to 0, `.5s` settle-wide; composer goes 221/768 to 24/549 (width and left animate); top buttons move `right 24 to 637`; a 4x20 grey drag handle fades in at `left 599, top 384`.
- Spec panel enters at `left 605, w 605`: `opacity .35s` + translateX 32 to 0 `.55s` settle-wide. It is an inset card (inset 12, radius 12, border) with header 69 px: file icon, "Specification.pdf", "/Drawings/Architecture"; right cluster `top 18, right 20, gap 12`: file-symlink in 32px well, chevron-left, "2 of 3" + chevron-down, chevron-right, maximize-2, x. Toolbar: page "12", "/ 48", tools search, highlighter, pen-line, download, "65%". Page: 440 wide, white, Arial 11/17, shadow.
- Highlight: the passage "Stair core doors: EI 60-Sa, self-closing, with smoke seals." gets yellow `rgb(250 204 21 / .45)` over `.4s ease` after a `.45s` delay (visible in f0145, solid by f0167).

### 2.8 Changes list, empty detail (phases 12 to 13, f0172 to f0187)
- Phase 11 (f0168 to f0171): Changes nav pressed. Phase 12: Chat fades out, Changes fades in `.3s`.
- Header "Changes" 24/17; right: "Checked just now" caption muted + Refresh (rotate-cw icon + label, raised white button with card shadow, h 40).
- List card `left 24, top 64, 340x700`. Search row 61 px, border-bottom: field `left 16, top 14, 266x32` bg well, search icon + "Search changes..."; filter button 36x36 bordered `left 288, top 12` with sliders-horizontal. Nothing else in the header. Filters live behind that button.
- Groups: "Today" row h 48 (semibold + chevron-down), "New versions" h 26 + count badge "3", 3 rows (mx 12, h 70, radius 8): 24px tile bg `#faeedc` with orange history icon; name 13 semibold single line; meta caption "12 changes · Architecture"; AI mark + discipline caption. Then "New documents" + "412" and 3 rows with file-plus icon.
- Detail card `left 372, top 64, 814x700`; empty state centred: 40px well tile (radius 12) with inbox icon 24px, "Nothing open" 14 semibold, "Pick a change from the list to read what moved." muted.
- Phase 13 (f0184 to f0187): row 0 pressed: ripple at about (258,240), row bg `rgb(0 0 0 / .06)`.

### 2.9 Changes detail, Plain (phase 14, f0188 to f0212)
- Empty state fades out, detail rises (opacity `.35s`, translateY 16 to 0 `.55s`).
- Header: title "A-102 Floor plan, Level 2.pdf" 16 bold at `16/16`; path caption at `16/43`; at `16/64`: tag "New version" (h 22, radius 10, bg `#faeedc`, text `#8c4321`), then file icon "Version 5", arrow-right, file icon "Version 6". Meta `dl` top 28 right 16, gap 24: "Uploaded / 2 Nov 2026", "Discipline / Architecture" + AI mark.
- Compare box: `left 16, right 16, top 108, bottom 16`, 1px border, radius 8. Toolbar 49 px, border-bottom: segmented control (h 32, radius 10, bg well, p 4) with "Plain" selected (white pill, card shadow), "Wipe", "Overlay"; checked 16px dark box + "Change boxes"; spacer; minus, "100%" (w 46), plus, maximize-2 (ml 27). Here "Export" sits in the readings pane header, not the toolbar.
- Canvas 499x525: sheet 479x338.35 at `left 10, top 93` (so there is empty well above and below the sheet, canvas is not tightly fitted). 14 change boxes on the sheet; readings pane to the right (see 3).

### 2.10 Wipe with "Drag to compare" (phase 15, f0213 to f0216)
- Wipe segment pressed (scale .94, ripple at the segment), becomes the selected pill. The clip starts moving 0% to 50% over 1.5 s `cubic-bezier(.45,.05,.55,.95)`; labels and seam fade in `.3s`; pill "Drag to compare" visible next to the handle.

### 2.11 Wipe settled (phases 16 and 17, f0217 to f0272)
- Phase 16 (f0217 to f0236): pill fades out; seam retargets to 76% (same 1.5 s curve). Phase 17 (f0237 to f0272): seam retargets to 34%, then holds for 3.6 s. This is the idle frame and the one to match for screenshots.

---

## 3. Wipe compare in full

Canvas 499x525 inside the compare box (box left of the readings pane).

| Part | Spec |
|---|---|
| Layers (bottom to top) | 1 previous sheet (Version 5) full; 2 white layer holding the current sheet (Version 6) with `clip-path: inset(0 0 0 X%)`, so the current sheet is visible only to the right of the seam; 3 change boxes (always on while "Change boxes" is checked, drawn above both); 4 wipe UI |
| Motion | X animates 0 to 50 to 76 to 34 percent. The clip, seam, handle and both labels all share `1.5s cubic-bezier(.45,.05,.55,.95)` so they travel as one object |
| Seam | 2 px `#1a1a1a`, full canvas height (0 to 525), at X% of canvas width |
| Handle | 28px circle `#1a1a1a`, grip-vertical icon white, card shadow, centred on the seam vertically (about y 262) |
| "Drag to compare" | pill `#1a1a1a`, white 13 semibold, px 10 py 4, radius full, 20 px right of the handle; phase 15 only |
| Left label | "Version 5": h 24 bar along the top of the canvas from 0 to X%, bg `rgb(242 242 242)`, text 12 muted-dark, left aligned |
| Right label | "Version 6 · Latest": h 24 bar from X% to the right edge, bg `#1a1a1a`, white text. Width and left animate with the seam, text stays pinned near the bar start |
| Change boxes | rect given as sheet fractions. Fill = colour at 18%, 1px inset stroke in the full colour, radius 1. Colours: added `#367c48` (green), removed `#ca482a` (red), edited `#d86b2b` (orange). Min size 9 px. Badge: 16px circle `#1a1a1a`, white 10 semibold number, centred on the box's top-left corner. Numbering follows reading order of the pane (1 removed wall, 2 added revision row, 3 added door, then the small edits) |
| Zoom/maximise | minus / "100%" / plus / maximize-2 at the right of the toolbar, only |
| Segmented control | "Plain" "Wipe" "Overlay", selected = white pill with card shadow; the press on Wipe is the only click in the tour |
| "Change boxes" | 16px square, dark fill with white check when on, label 13 medium |

Readings pane (right of the canvas, `border-left`, flex 1):
- Header h 32, border-bottom: "Version 5" (w 126), "Version 6", then right-aligned download icon + "Export" (13 medium).
- Each reading (3 shown), px 12 pt 10 pb 8, border-bottom: 20px dark number badge at `top 4, left 4`; two thumbnails side by side, 118x68, previous then current, each zoomed on that change's rectangle (zoom = min(118/(w*1.5), 68*aspect/(h*1.5), 900), centred on the region), 1px border; below them the AI mark (14px, "Read by AI") then a 2-line clamped sentence, e.g. "The partition wall on grid E between rows 4 and 6 has been removed, merging rooms 205 and 206."
- Header strings and the three sentences are verbatim in `02-phase-map.md` section 8/9.

---

## 4. Gap table

Ours = screenshots in `shots/` (1280x800). P1 = visible in a judge demo.

| # | Stoa element / behaviour | Ours now | What to change | Pri |
|---|---|---|---|---|
| 1 | Rail 64 px wide; panel `left 64` (panel 1210 wide) | Rail is 104 px; panel starts at x 104 (1170 wide). All cards sit 40 px further right | Set rail width 64, panel left 64, width 1210, keep top 6 / h 788 | P1 |
| 2 | Logo = mark only; no wordmark | Rail shows the full "STOA PRO" lockup text at top-left, wider than the 64 px rail | Mark only at `top 24, left 17`, plus tiny "PRO" pill (section 5) | P1 |
| 3 | Project mark (40px photo + org badge) at `top 85, left 9` | Missing | Add a 40px project tile with org badge at the same spot (our project name/initials, not Stoa art) | P1 |
| 4 | Nav 8 items, 40x40 at `top 152 + i*48`, radius 12, active `white/.16` | Items are 52x52 active pill, pitch 62 (centres y 125 to 559), active fill looks mid-green not white 16% | Re-space to pitch 48 from top 152, 40x40, radius 12, active `rgb(255 255 255 / .16)` | P1 |
| 5 | Avatar "AK" at `top 744, left 12` | Missing | Add 40x40 avatar tile at the bottom of the rail | P1 |
| 6 | No footer text | "Connected workspace" in 8px at the bottom-left of every page | Remove, or move it to the avatar tooltip | P1 |
| 7 | Data file rows: 50 px high, 53.5 pitch, checkbox, file tile, name, "size · date", versions, ellipsis | Rows about 80 px pitch, no checkbox, meta is "CubiCasa5K/Floor plans · 1 page", date and a "PNG" tag at the right, one row shows size above date | Row h 50 / pitch 53.5, add checkbox and ellipsis, meta = "size · date", revisions slot instead of the PNG tag (put the type in the tile) | P1 |
| 8 | Folder card: folder-plus + search icons, All Files row 308x40, tree rows 30 px | Search only; tree pitch 30 matches, All Files row matches. Card is at x 128, 40 px too far right (gap 1) | Add folder-plus icon; fix by gap 1 | P2 |
| 9 | Files card header "Architecture" (folder name), "Files (10)" | Header "All Files" / "Files (386)" | Fine functionally; use the selected folder name; keep count | P3 |
| 10 | Viewer: header (name, path, "Compare" chip, maximize, x), toolbar with search, scan-text, pen-line, download, "65%" | Header has a 2D/3D toggle and a Compare chip; toolbar has search, download, "100%"; missing scan-text and pen-line | Keep 2D/3D (our 3D step) but style as a segmented control h 28; add scan-text + pen-line icons; default zoom label is fit-to-width | P2 |
| 11 | Viewer canvas holds only the sheet, sheet fills height | Sheet is centred and small, then a caption, licence line, and two buttons ("Ask about it", "Visualise it") eat 150 px below | Move actions into the viewer header or a bottom bar overlay; hide licence text into an info popover; let the sheet fill the canvas | P1 |
| 12 | Viewer rises over the files card (opacity .35s + translateY 16 to 0 .55s, overshoot ease) | Appears to switch instantly (not verifiable from still) | Add the `q` rise and ripple/press feedback | P2 |
| 13 | Changes header "Checked just now" | "Checked at 23:32" | Use relative text ("Checked just now" then "2 min ago") | P2 |
| 14 | Changes list hides filters behind the sliders button | Type / Discipline / Folder dropdowns shown inline under the search field (adds 70 px and breaks the 61 px search row) | Put the three selects in a popover opened by the sliders button; default hidden | P1 |
| 15 | Group heading "Today" with chevron, then "New versions 3" | Date headings ("19 May 2017") then "New versions 2"; correct idea | Keep dated groups for real data, but use the "Today / Yesterday / date" labels and h 48 / h 26 heights | P3 |
| 16 | Version row h 70: tile, name (1 line), "N changes · Discipline", AI mark + discipline | Row shows name, "7 changes", "Structural · Vacation Rental/Structural" and a stray "03:00" line that clips into the next row (rows overlap by about 10 px) | Remove time line; two-line meta max; fix row height so text does not overflow | P1 |
| 17 | Detail header: title, path, "New version" tag, Version N -> Version N+1; meta dl at right | Same structure plus an "Open in Compare" underlined link between header and compare box; version labels carry dates ("Version 3 · 2017-05-18") and wrap; meta shows "Source: pdf-diff" | Move "Open in Compare" into the compare toolbar as a ghost button; shorten version labels to "Version 3" with the date as tooltip; drop the Source field | P1 |
| 18 | Compare box: sheet 479x338 centred horizontally in canvas 499, readings pane narrow on the right | Sheet is about 455x320 and the readings pane is about 265 wide, pane has only text | Match canvas 499, sheet 479, `left 10, top 93` | P2 |
| 19 | Readings pane: header (Version 5, Version 6, Export), cards with number badge, before/after 118x68 zoomed thumbnails, AI mark + 2-line text | Pane header shows "Version 3 · 2017-05-18 / Version 4 · 2017-05-19" over a single paragraph of summary, numbered dots over text with no thumbnails; "Minor edits (6)" disclosure underneath | Build per-change cards with two 118x68 zoomed thumbnails (crop previous/current at the box rect), badge, AI mark, 2-line clamp; keep Minor edits as a footer row | P1 |
| 20 | Wipe: seam 2 px + 28px handle + labels "Version 5" (light) and "Version 6 · Latest" (dark) as 24px bars; clip 1.5 s | Wipe exists on the compare page and in the Changes toolbar; I did not capture its look. The compare page default is "Side by side" with two boxed images | Verify seam and handle styling against section 3; make Wipe the default on open from Changes, with the 0 to 50 to 76 to 34 percent settle on first open; add "Drag to compare" hint pill | P1 |
| 21 | Change boxes: tinted fill 18%, 1px stroke, 16px black number badge on top-left corner | Boxes show as thin outlines with 20-ish px badges at top-left; fills barely visible; a note box "7" sits at the title block with its badge detached | Use 18% fill and 1px stroke by kind (added/removed/edited), badge 16px; min box 9 px | P2 |
| 22 | Compare is a nav destination ("Compare documents") but the tour never opens it | Our Compare page: title "Compare", H2 "Compare versions" and 3 dropdowns row, then Side by side / Wipe / Overlay, two images and a text panel; More nav item looks highlighted along with Compare (two highlighted rail items) | Not in the demo path: lower priority. Fix double-highlight; drop the redundant H2 and use the same toolbar as Changes detail | P2 |
| 23 | Chat answer: "Show thought process", bold lead with chip, list, "Where it is set out", file chip, Sources pill | Ours (prod-evidence): bold lead + chip, bullet, then a "How we know" evidence card with Found/Checked steps, "Cross-checked 88%", file chip, "Sources 1", speaker, "Export report", "Visualise it", "Take-off sheet", "$0.0000" | Keep the evidence card (it is our edge) but order and spacing as Stoa's block, and put the cost badge at caption size in muted colour at the end of the row; the action buttons wrap on one line | P1 |
| 24 | Chat split with source panel; yellow passage highlight `rgb(250 204 21/.45)` | Our source panel shows a boxed region on the drawing (not captured in the shots I had) | Verify against 2.7: panel at `left 605, w 605`, inset card, header with "2 of 3" pager | P1 |
| 25 | Chat empty: greeting, four 160x96 starter cards, composer 102 high, disclaimer | Not captured in ours (unverified) | Check against 2.3 | P1 |
| 26 | Chat thinking: shimmering three-step line | Ours has "Show thought process" disclosure at the end; steps live not captured (unverified) | Check shimmer + the three step texts (use our real steps) | P2 |
| 27 | Interaction feedback: 52px grey ripple, `scale(.94)` presses, `.3s` fades between screens | Not observable from stills | Add ripple + press scale on nav and primary buttons; `.3s` scene fade | P2 |
| 28 | Header right: Refresh is a raised white button with a rotate icon | Matches closely (white pill with border and rotate icon) | none | n/a |

---

## 5. Logo note (64 px rail)

Stoa: mark only, 30x30 at `top 29, left 17`, project tile at `top 85`.

Proposal for "mark + PRO", keeping the project mark where Stoa has it (`top 85`):
- Our mark: 30x30 at `left 17, top 22`.
- "PRO": a pill centred under the mark, `top 56, h 14, w 28, left 18`, radius 4, bg `rgb(255 255 255 / .16)`, text white 9px / 14px semibold, letter-spacing 0.08em, uppercase, centred. That ends at y 70, leaving 15 px before the project tile.
- If the mark must stay at `top 29` for exact parity: mark `top 29`, pill `top 62 to 76`, 9 px gap to the project tile. Still fits.
- Do not place "PRO" beside the mark: the rail is only 64 px, 30 + 4 + 18 px of text leaves under 6 px margins.
- Tooltip / accessible name: "Hologram Pro". No wordmark text in the rail.

---

## 6. Top 10 P1 gaps (summary, 150 words or fewer)

1. Rail is 104 px; Stoa is 64, panel at left 64.
2. Rail wordmark lockup: use mark only plus a small "PRO" pill.
3. Missing project mark and avatar; nav pitch is 62, not 48.
4. Remove the "Connected workspace" footer.
5. Data rows: 50 px, checkbox, "size · date", ellipsis.
6. Viewer: drop the caption, licence text and buttons below the sheet.
7. Changes list: hide Type/Discipline/Folder behind the sliders button.
8. Fix row overflow (the "03:00" line overlaps the next row).
9. Readings pane needs numbered cards with before/after 118x68 thumbnails.
10. Wipe: open in Wipe with the 0, 50, 76, 34 percent settle, "Drag to compare", and the labelled bars.

## M-SHELL RESULT
- Branch final/mirror-shell, last commit 1ee74ae. tsc clean, vitest 492 passed.
- Done: 64px rail (mark + PRO pill, project tile with org badge, Stoa nav order, avatar, no footer), Data rows (checkbox, type tile, size/date, versions, ellipsis menu), viewer rise animation + toolbar, licence credit kept in viewer footer / info popover, chat header buttons at .5 opacity until a chat exists, split panel slide-in (opacity .35s + translateX 32 to 0 .55s), yellow highlight rgb(250 204 21/.45) after .45s, reduced-motion handled.
- Screenshots: results/final/M-SHELL/v3-data.png, v3-data-open.png, v3-chat.png, v3-chat-thinking.png, v3-chat-answer.png, v3-chat-split.png (pair with refs/stoa-hero/desktop-frames f0025, f0059-f0167).
- Deviations: folder tree has no file rows (no selected-file pill); folder-plus icon and 2D/3D toggle restyle skipped; "How we know" card and cost badge kept.
- CROSS-FILE touched: none outside web/src and results/final/M-SHELL.
- NEEDS: Playwright e2e specs in web/e2e not re-run/updated (rail layout, "Connected workspace" now visually hidden, format badges sr-only, More menu = Help only); LEAD to run e2e.

## M-CHANGES RESULT
Status: PARTIAL (all build items done; Playwright e2e spec updated but NOT run: heavy.sh slots stayed busy).
Branch final/mirror-changes, last commit 95d8f33 (pushed). tsc clean; vitest full suite 89 files / 509 passed, 9 skipped (new: sheet-compare math 13, SheetCompare component 4, changes-screen updated).
Real pairs checked in browser at 1280x800 against live API: ser:vacation-rental--a500-0b3550:1 (6 changes), ser:vacation-rental--a102-1afb4f:1 (13 changes). One page image returned a transient 500 once: the compare showed "The previous sheet ..." message instead of an empty canvas (robustness path works).
Built: reusable `web/src/components/sheet-compare.tsx` (+css, `lib/sheet-compare.ts`, `lib/sheet-export.ts`): Plain/Wipe/Overlay, seam 0 to 50 over 1.5s then idle, drag/touch/keyboard grip, "Drag to compare" pill (first open only), Version A / "Version B - Latest" bars, boxes (18% fill, 16px badge), zoom/pan, card or box click zooms (capped 5x), Escape returns, 118x68 before/after thumbs, collapsed minor edits (expanded when all are minor), HTML Export. Changes list: filters in a popover, New versions / New documents groups shown by default, no row overflow, selected row black 6%. Detail: h3 title, short version labels with date tooltip, no Source line, no Open-in-Compare link.
Screenshots: results/final/M-CHANGES/ 00-list, 01-wipe-open, 02-wipe-settled, 03-overlay, 04-plain, 05-card-zoom, 06-filters. Stoa pairs (main tree refs/stoa-hero/desktop-frames): 01 vs f0216, 02 vs f0237, 03 vs f0212. No side-by-side composites made (no PIL).
Known gaps: on pairs where the engine rates every change "minor", cards show text from readChange (callout/linework) rather than Stoa-style sentences. Overlay tint is subtler than Stoa.
CROSS-FILE: web/src/styles/app.css (dead comparison rules removed; .change-row restyled; h2 to h3 header rule).
NEEDS: when final/changes (engine/revision_compare.py, POST /api/changes/compare) lands, feed its changes into SheetChange[] (id, n, kind, bbox, text, small) in changes-screen.tsx; SheetCompare needs no change. Run e2e/changes.spec.ts via heavy.sh to confirm.
