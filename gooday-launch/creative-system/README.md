# Gooday creative system (zero extra API cost)

Makes Meta ad creatives (1080×1350 feed and 1080×1920 story/reels) from a library of backgrounds and the
transparent master pouches, then scores them, checks every claim and sorts them into approved / rejected /
internal. Python + Pillow + numpy only: no paid APIs, no AI models, no GPU. A batch of 24 creatives takes about
70 seconds on one CPU core and well under 1 GB of RAM, so it runs fine on an Intel-graphics laptop.

## Folders

| Folder | What |
|---|---|
| `input/backgrounds/` | **Drop your ChatGPT backgrounds here.** See `input/backgrounds/README.md` |
| `assets/masters/` | Transparent master pouches: `pouch_grape_fibre.png` (Justin's exact 29 Nov base pouch, cut out, not redrawn), `pouch_peach_collagen.png`, `pouch_magnesium.png` (same pixels, shape and layout, recoloured, pack text re-set in Fredoka) |
| `assets/source/` | The original base photo the grape master is cut from |
| `assets/fonts/` | Outfit (ad type) and Fredoka (pack type), both SIL Open Font License |
| `config/products.json` | Per SKU: pack text, colours, facts allowed in copy, status (`active` or `internal`) |
| `config/copy_bank.json` | Headlines, subs, chips, waitlist CTAs and slot templates (all Green per brain/claims.md) |
| `config/claims_rules.json` | The claims gate, mirrored from brain/claims.md |
| `src/gooday_creative/` | The generator |
| `tools/` | One-off builders (need opencv + scipy): masters, base-scene plate, studio backgrounds |
| `output/<date>/run-<HHMM>/` | Results when run locally |

## Run it

```
pip install pillow numpy          # once
cd gooday-launch/creative-system
PYTHONPATH=src python -m gooday_creative.run                        # 8 concepts, feed + story, active SKUs
PYTHONPATH=src python -m gooday_creative.run --concepts 12 --formats feed --skus grape_fibre
PYTHONPATH=src python -m gooday_creative.run --include-internal     # also magnesium (internal only)
```
On Windows PowerShell: `$env:PYTHONPATH="src"; python -m gooday_creative.run`.

Each run writes `approved/`, `rejected/`, `internal/`, `manifest.json` (copy, scores, reasons, claim notes,
competitor inspiration per creative), `contact-sheet.png` and `miro_queue.json`.

## How a creative is made

1. **Plan**: picks background × SKU × layout combos, spreading variety; backgrounds tagged for a SKU are used
   for that SKU; a few mismatched pairs are always included so rejections stay visible.
2. **Copy**: headline + sub + chips + waitlist CTA from `copy_bank.json` (founder-approved lines first, then
   two-beat templates). The not-on-sale footer is always added.
3. **Background**: cover-cropped to the format (upscaling is measured and penalised), then analysed:
   colour, dominant hue, light side, noise, and the surface line the pouch stands on (from a sidecar or
   detected).
4. **Pouch**: scaled to the layout (40-58% of feed height, 34-47% of story height), white-balanced and exposed
   toward the scene, side-lit from the light direction, light-wrapped at the rim, grain-matched, then grounded
   with a contact shadow, an ambient-occlusion pool and a cast shadow away from the light (tinted with the
   scene colour, softer with distance).
5. **Type** in Justin's approved style: bold headline (auto dark ink or cream for contrast, scrim only if
   needed), hand-drawn underline under the key word, burst marks, sub, dark pill CTA, footer on a plain band
   when the photo behind it is busy.
6. **Claims gate** (`claims.py`): BLOCK (Red, wrong number, word from another SKU, missing footer), FIX
   (Amber/Open), INTERNAL (SKU not decided). Only PASS can be approved.
7. **Score** (`score.py`, 0-100, approve at 80): headline contrast, calm area under text, pouch separation
   from the background, colour harmony with the flavour, product size, resolution, surface fit, copy length,
   scene exposure, no scrim. Hard rejections: contrast under 3:1, footer under 4.5:1, pouch blends in, pouch
   covers text or CTA, background tagged for another SKU, no surface to stand on, text outside story safe
   zone, background upscaled more than 1.8×.

## Layouts (structure only, adapted from long-running competitor ads; see brain/marketing.md)

`hero_center` (Justin's "Fibre, made easy." base + Vital Proteins two-beat), `stack_left` (Justin's "No mixing.
No shaker. Just squeeze." + DAVID three beats), `side_right` (Justin's "A little treat." + LMNT), `pointout`
(AG1 / Bloom feature pointout), `minimal` (OLIPOP / Zeroed: the pack carries the words), `band_top` (Grüns
solid field + flavour band). Story versions keep text out of the top 250 px and bottom 330 px.

## Product rules baked in

- Grape fibre = the exact original pouch. Never redraw it: rebuild with `python tools/build_masters.py` only
  if the base photo changes.
- Peach = collagen (23 Nov Round 3 decision). **Open**: Justin's 3 Dec peach ad used Fibre + Greens; if he
  moves peach to fibre, change `pack` and `facts` for it in `products.json` and run
  `python tools/build_masters.py --variants`.
- Magnesium = `internal` (not decided; sleep/relax claims blocked; added minerals in jelly are a regulatory
  question). Its creatives go to `internal/`, never to Miro as approved.
- Every creative carries: "Not on sale yet. Concept pack shown. Nutrition figures are targets and will be
  confirmed before launch."

## Changing things

- New headline: add it to `copy_bank.json`. If it breaks a rule, the run rejects it and says why.
- claims.md changed: update `claims_rules.json` in the same commit; run `python tests/test_claims.py`.
- Tune scoring: weights and `APPROVE_AT` at the top of `src/gooday_creative/score.py`.
