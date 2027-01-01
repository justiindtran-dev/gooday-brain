# Product

**Fibre Anywhere by Gooday**: one squeeze jelly stick a day. Sold as a **general food** in Australia (not a TGA medicine, not a sports food). Targets for factories to quote against, not lab results.

## Current spec (decided 29 Dec 2026, Justin; see [decisions.md](decisions.md))

| | Fibre Anywhere (launch product) |
|---|---|
| Format | **25 g squeezable jelly stick**, 1 stick = 1 serve (format decided 12 Dec 2026) |
| Box | **10 sticks per box** (29 Dec 2026). Sold as 1, 2 or 3 boxes (30 Dec 2026, see Price) |
| Hero | **5 g dietary fibre per stick** (29 Dec 2026; design about 5.5 g so lab results stay at or above 5 g). Resistant dextrin + acacia gum + PHGG ([formulation.md](formulation.md)). Supports "good source of fibre" (≥4 g), needs Compliance. **1 Jan 2027: Justin confirmed 5 g for the ACORN recipe** (source, written or lab test, and whether it covers the konjac-free recipe: not stated) |
| Extras | About 1 g greens powder in the current formula (proposal, not decided) |
| Energy / sugar | About 15 to 18 kcal EST; under 2 g sugar target; stevia (Reb M) + monk fruit |
| Gel | Pectin or gellan (vegan). No konjac, glucomannan or carrageenan |
| Flavours | Blog images (22 Dec) show mixed berry and white peach; not in decisions.md yet, so confirm before print |
| Shelf life ask | 12 months, no fridge |
| Price | **The Getaway** 1 box / 10 sticks **A$29.95**; **The Travel Buddy** 2 boxes / 20 sticks **A$54.95**; **The Long Haul** 3 boxes / 30 sticks **A$74.95**; free shipping on all (decided 30 Dec 2026). In Shopify, **not public during the waitlist** |
| Launch perk | "First 100 founding travellers" = the **first 100 orders**, not sign-ups (29 Dec). Offer wording in its own thread, needs Compliance |

## On hold: collagen line (29 Dec 2026)
Paused, not dropped. Last spec, kept for a restart: peach, 6 g hydrolysed collagen peptides (bovine or marine, open; 6 g decided 7 Dec 2026), Kakadu plum + acerola, gellan or gelatin gel, about 25 kcal per 25 g stick. Formula: [formulation.md](formulation.md) section 3b and "25 g stick (12 Dec)". No collagen samples, quotes or new ads while on hold.

## History (22 Nov to 12 Dec 2026)
Two lines were planned: fibre + greens (green apple, grape; 6 g then 7 g fibre, ~2 g greens) and collagen (peach, 6 g), in 120 g pouches, then 25 g sticks at 14 per pack with a 28-pack at A$59. Source: Notion [Product spec](https://app.notion.com/p/41514ab463ca814c8105ecc08b6c002c) (not updated for 29 Dec).

## Non-negotiables
- **No konjac, no glucomannan.** ACCC permanently bans konjac mini jelly cups. No firm-setting carrageenan blends unless approved. Soft enough to drink through the spout.
- Pack warning: "Squeeze slowly. Not suitable for children under 5."
- **No added vitamins** until the regulatory consultant answers. Jelly isn't a permitted food for added vitamins under Std 1.3.2 / Schedule 17.
- Marine collagen means a **fish allergen** declaration (collagen on hold).

## Open product questions
- ~~Format~~: decided 12 Dec 2026, 25 g stick. See [decisions.md](decisions.md).
- ~~Bag size~~: decided 29 Dec 2026, 10 sticks per box (was 14 + 28 on 12 Dec). Sold as 1, 2 or 3 boxes (30 Dec).
- ~~Fibre amount~~: decided 29 Dec 2026, 5 g per stick.
- ~~Launch price and box sizes~~: decided 30 Dec 2026 (Getaway / Travel Buddy / Long Haul).
- Flavours for Fibre Anywhere (site shows mixed berry and white peach; confirm).
- Collagen source and halal: parked while collagen is on hold.

## Evidence and safety
- Full ingredient review: `../daily-bots/reports/2026-11-22-nutritionist.md`. Short version: fibre evidence is solid; collagen skin evidence is contested and 5 g is at the low end; no collagen health claim exists in Australia.

## Packaging
- **29 Dec 2026:** pack is a 10-stick box with 5 g fibre per stick (Fibre Anywhere, travel look per [brand-strategy.md](brand-strategy.md)). The pouch notes below are history; any art that says 6 g, 7 g, 14 sticks or pouch is out of date.
- **AD POUCH BASE (Justin, 29 Nov 2026: "this is how the pouch should look ... use this as a base for our ads moving forward")**: `../gooday-launch/static-ads/source/pouch-base/green-grape-tear-top-base.png` (copy in static-ads/style-references/2026-11-29_gooday-green-grape-pouch-base.png). Tear-top pouch (no spout or cap) with TEAR HERE notch on the narrow top, glossy mint-green film, white/cream lower band; front: lowercase "gooday" wordmark with smile, "FIBRE + GREENS JELLY" pill, big "6 g fibre per pouch", real-looking green grapes on pack, "Green grape FLAVOUR" on the cream band. Scene in the reference: warm cream backdrop, soft leaf shadows, travertine stone plinth, wet green grapes and green apples (whole + halved), dark green headline + pill CTA. This replaces the old spouted shape and the stand-in re-skin as the base for ALL new ads. Other flavours (green apple, peach collagen) follow the same pouch shape, layout and finish with their own colour and fruit. Concept artwork, not a printed pack; ads still need the not-on-sale footer.
- **Master pouch assets (4 Dec 2026)**: transparent cut-outs for ads in `../gooday-launch/creative-system/assets/masters/`: grape fibre = the AD POUCH BASE cut out pixel for pixel; peach collagen (master still shows 5 g; pack is now 6 g per the 7 Dec decision, rebuild needed) and magnesium (concept, internal) use the same silhouette, layout and finish. Pack text per SKU lives in `creative-system/config/products.json`.
- Final round 3 designs: `../gooday-launch/pouch-designs/final-with-critique/` (fronts, backs, outer bags, shelf test). Critique and claims on pack: `CRITIQUE.md` there.
- Still open: grape colour may read as mint; back-panel text size needs a real-size print proof; fruit photos are mockup-only (licence).
