# Marketing bot, morning run 04:58, Mon 30 Nov 2026

Justin's new rule from 29 Nov is in force: every ad uses the tear-top POUCH BASE (`gooday-launch/static-ads/source/pouch-base/green-grape-tear-top-base.png`). He asked to save credits, so this run makes exactly 2 designs, both green grape. Both are built from the base photo itself and contain no new pouch render.

Folder: `gooday-launch/static-ads/daily/2026-11-30/run-0458/` (finals, plus v1 and v2 of each; scripts in `source/`).

## Method
- `source/cleanplate.py` makes a clean plate. It removes the old "Fibre, made easy." headline and subline with a text-only colour mask (the dark-green type, not the leaves), then inpaints, blurs to match the out-of-focus backdrop and adds grain back. The "Meet Gooday" pill is replaced with travertine copied from the same rows of the plinth and Poisson-blended. The pouch, fruit, leaf shadows and plinth are the original pixels.
- `source/compose.py` reframes the plate to 1080x1350. Fruit and pouch scale together (a camera zoom), so the pack stays true to size next to the grapes (ACCC 128/26). It then sets new type in dark green bold sans (Inter Display ExtraBold, ink sampled from the base headline), adds a dark-green pill CTA "Join the waitlist →" in the base's style, and puts the footer on a dark scrim (86% opacity) in 2 lines at 23 px.
- The only photo source is Justin's base (see `source/PHOTO-CREDITS.txt`). No competitor assets are used.

## D1 "Fibre isn't a chore when it's a pouch." (`D1_FibreNotAChore.png`)
- **Angle:** the "[X] isn't [X]…" pun-line structure from Grüns' longest runner in the swipes, made about the format (no character, no season, no discount).
- **Copy:** headline "Fibre isn't a chore / when it's a pouch."; sub "6 g fibre per pouch. Squeeze and go."; CTA "Join the waitlist".
- **Framing:** the base layout at 1:1 scale, with the pouch at 60% of frame height.
- **Competitor reference:** Grüns (Meta), caption "A fairytale isn't a fairytale without a little fiber." (swipe-03 card 3). Stats from TrendTrack: 74 days (14 Sep to now), rank 22/278 (8%, trending down), 2 variations, no targeting data. Ad ID not visible. Meta Ad Library is blocked by the proxy. Crop: `static-ads/daily/2026-11-30/refs/gruns-fairytale-pun-swipe03.png` (internal only).
- **Borrowed and changed:** we kept the playful sentence shape around fibre. We dropped the licensed character, the "discount is insane" and "limited edition" offer, and the busy collage. Ours is one calm real-scene product shot.

## D2 "Fibre, up close." (`D2_FibreUpClose.png`)
- **Angle:** one oversized product as the whole ad (study pattern 3).
- **Copy:** a one-line headline at 126 px; no sub, so the pack's "6 g fibre per pouch" carries the number; CTA "Join the waitlist".
- **Framing:** the same scene zoomed 1.12x with a slight warm late-light vignette, so the pouch fills 71% of frame height.
- **Competitor reference:** Grüns (Meta), a giant single-gummy macro on a dark field (swipe-03 card 2). Stats from TrendTrack: 14 days (13 Nov to now), rank 18/278 (7%, trending up), 2 variations, target US. Ad ID not visible. Crop: `static-ads/daily/2026-11-30/refs/gruns-giant-gummy-macro-swipe03.png` (internal only). It is a short run, not yet proven by run length.
- **Borrowed and changed:** we kept "one big product fills the frame, minimal words". We dropped the Black Friday tape, the "55% off" and "free gifts" lines and the dark promo field. Ours is a real stone-and-fruit scene with a statement headline.

## Design loop

| Criterion | D1 v1 | D1 v2 (final) | D2 v1 | D2 v2 (final) |
|---|---|---|---|---|
| Scroll-stop in 1 s | 4 | 4 | 4 | 5 |
| One clear message | 4 | 4 | 5 | 5 |
| Product visible | 5 | 5 | 5 | 5 |
| Readable at thumbnail | 4 | 4 | 4 | 5 |
| Brand look | 4 | 5 | 4 | 5 |
| Clear CTA | 3 | 4 | 3 | 4 |
| Believable, no hype | 5 | 5 | 5 | 5 |
| Looks real, not AI | 4 | 4 | 4 | 4 |

**v1 flaws, all fixed in v2:**
1. On both designs, the CTA pill was half under the footer scrim, so the pill was cut and the CTA scored 3. It now sits 14 px above the scrim, on the plinth.
2. The footer broke into a long line plus an orphan "before launch." It is now 2 balanced lines.
3. D1 used straight apostrophes and the sub was cramped under the headline. It now uses typographic ’ and the sub sits 8 px lower.
4. In D2, the 1.15x zoom pushed the pouch base under the CTA. Dropping to 1.12x puts the pack fully above the pill.

**Still open:**
- "Looks real" is 4, not 5. The base is a concept render (very clean film and fruit), not a photo of a printed pouch.
- D2's 1.12x upscale is slightly softer than D1.
- The two designs share one scene. They differ in headline structure and pouch scale only (credit-saving run).

## Compliance bot (final copy, checked against claims.md incl. 27-28 Nov rules): PASS

| Text | Ruling |
|---|---|
| "Fibre isn't a chore when it's a pouch." | PASS. This is a format statement with no body, health, result or comparison claim. |
| "6 g fibre per pouch." | PASS. Green. It is the target for green grape, and the footer says the figures are targets. |
| "Squeeze and go." | PASS. Green (Format). |
| "Fibre, up close." | PASS. Descriptive, no claim. |
| "Join the waitlist" | PASS. No supply-timing words ("coming soon", "launching") and no "first", "most" or "#1". |
| No kcal line | Correct. "About 25 kcal" is allowed for green grape fibre, but it is not used (Justin's taste: no calorie-led copy). |
| Pack front ("FIBRE + GREENS JELLY", "6 g fibre per pouch", "Green grape flavour") | PASS as allowed pack-front text under the POUCH BASE rule. Note: "greens" at about 2 g is still an Open question for headlines; here it appears only on the pack, and no copy says "your daily greens". |
| Footer "Not on sale yet. Concept pack shown. Nutrition figures are targets and will be confirmed before launch." | PASS. Full wording, on a dark scrim, 23 px cream, readable on a phone (27 Nov rule). |
| Images (ACCC 128/26) | PASS for a waitlist ad. It is a concept render with the footer, shown at true scale against real-size fruit, with a normal fill and no jelly shown. Before pre-orders or any price, the image must be a photo of a real printed pouch. |
| Competitors | No competitor is named and no competitor assets are used. The swipe crops stay internal. |

No FIX needed.

## For Justin
1. Approve D1, D2, both or neither?
2. Can we get a phone photo of a printed mock-up of this tear-top pouch? It is the step from "looks real" 4 to 5.
