# Product

One squeeze jelly stick a day (25 g stick, decided 12 Dec 2026; earlier work says pouch). Sold as a **general food** in Australia (not a TGA medicine, not a sports food). Targets for factories to quote against, not lab results.

## The two lines (as of 22 Nov 2026)

|  | Fibre + greens (Angle B, "superfood") | Collagen (Angle A) |
|---|---|---|
| Flavours | Green apple, grape (peach fibre also designed) | Peach |
| Hero | 6 g fibre (resistant dextrin or soluble corn fibre + apple pectin; acacia fibre worth asking about) | 6 g hydrolysed collagen peptides (bovine or marine, say which); 6 g decided by Justin 7 Dec 2026 (was 5 g) |
| Extras | ~2 g greens (spinach, kale, wheatgrass); print the amount | Kakadu plum (vitamin C as whole food) |
| Energy | ~25 kcal | ~35 kcal |
| Sugar | Under 2 g; stevia or monk fruit + erythritol | Same |
| Gel | Pectin or gellan (vegan) | Gelatin or pectin |
| Format | **25 g jelly stick** (decided 12 Dec 2026; was 120 g pouch) | Same |
| Pack | **14 sticks** core offer, 28-pack also offered (decided 12 Dec 2026); free shipping | Same |
| Shelf life ask | 12 months, no fridge | Same |
| Retail idea | A$59 for 28 (A$1.80 to 2.30 a serve; price not yet set for the 14-pack), subscribe and save | Same |

Source: Notion [Product spec](https://app.notion.com/p/41514ab463ca814c8105ecc08b6c002c), updated with flavours from the final pouch designs.

## Non-negotiables
- **No konjac, no glucomannan.** ACCC permanently bans konjac mini jelly cups. No firm-setting carrageenan blends unless approved. Soft enough to drink through the spout.
- Pack warning: "Squeeze slowly. Not suitable for children under 5."
- **No added vitamins** until the regulatory consultant answers. Jelly isn't a permitted food for added vitamins under Std 1.3.2 / Schedule 17.
- Marine collagen means a **fish allergen** declaration.

## Open product questions
- ~~Format~~: decided 12 Dec 2026, 25 g stick. See [decisions.md](decisions.md).
- Collagen source (bovine or marine), and halal or not.
- Peach on both lines, or peach for collagen only (design critique suggests the latter).
- ~~Bag size~~: decided 12 Dec 2026, 14 sticks (28-pack also offered).

## Evidence and safety
- Full ingredient review: `../daily-bots/reports/2026-11-22-nutritionist.md`. Short version: fibre evidence is solid; collagen skin evidence is contested and 5 g is at the low end; no collagen health claim exists in Australia.

## Packaging
- **AD POUCH BASE (Justin, 29 Nov 2026: "this is how the pouch should look ... use this as a base for our ads moving forward")**: `../gooday-launch/static-ads/source/pouch-base/green-grape-tear-top-base.png` (copy in static-ads/style-references/2026-11-29_gooday-green-grape-pouch-base.png). Tear-top pouch (no spout or cap) with TEAR HERE notch on the narrow top, glossy mint-green film, white/cream lower band; front: lowercase "gooday" wordmark with smile, "FIBRE + GREENS JELLY" pill, big "6 g fibre per pouch", real-looking green grapes on pack, "Green grape FLAVOUR" on the cream band. Scene in the reference: warm cream backdrop, soft leaf shadows, travertine stone plinth, wet green grapes and green apples (whole + halved), dark green headline + pill CTA. This replaces the old spouted shape and the stand-in re-skin as the base for ALL new ads. Other flavours (green apple, peach collagen) follow the same pouch shape, layout and finish with their own colour and fruit. Concept artwork, not a printed pack; ads still need the not-on-sale footer.
- **Master pouch assets (4 Dec 2026)**: transparent cut-outs for ads in `../gooday-launch/creative-system/assets/masters/`: grape fibre = the AD POUCH BASE cut out pixel for pixel; peach collagen (master still shows 5 g; pack is now 6 g per the 7 Dec decision, rebuild needed) and magnesium (concept, internal) use the same silhouette, layout and finish. Pack text per SKU lives in `creative-system/config/products.json`.
- Final round 3 designs: `../gooday-launch/pouch-designs/final-with-critique/` (fronts, backs, outer bags, shelf test). Critique and claims on pack: `CRITIQUE.md` there.
- Still open: grape colour may read as mint; back-panel text size needs a real-size print proof; fruit photos are mockup-only (licence).
