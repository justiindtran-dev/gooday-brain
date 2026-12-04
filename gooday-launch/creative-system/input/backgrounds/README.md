# Backgrounds: drop images here

Put premium backgrounds made with ChatGPT (or your own photos) in this folder. The generator picks them up on
the next run. **No product in the image**: the system adds the Gooday pouch, its shadows and the text.

## File names

`<product>__<short-name>.png` (two underscores). Product tag: `grape`, `peach`, `magnesium`, or `any`.
Examples: `grape__marble-kitchen-morning.png`, `peach__beach-towel.jpg`, `any__linen-studio.png`.
A background tagged for one product is never used for another (the scorer rejects it).

## Best size

Portrait **1024×1536** (ChatGPT "portrait") works for both formats: feed needs no upscaling, story is
upscaled 1.25× (fine). Square 1024×1024 gets upscaled 1.9× for story and is rejected there.

## Prompt recipe for ChatGPT

> Photorealistic product-photography background, portrait 2:3, no product, no text, no logos. A [stone plinth /
> marble benchtop / linen tablecloth] in the lower third with clear empty space in the centre where a small
> pouch will stand, eye-level camera, [warm morning window light from the left with soft leaf shadows on a
> cream wall]. Real [green grapes and green apples, wet with droplets] to the left and right edges only.
> Plain, calm upper half for a headline. Soft natural shadows, shallow depth of field, muted colours.

Swap the fruit and colours per product: green grapes/apple + cream/sage (grape fibre); peaches + apricot/cream
(peach collagen); dark grapes + lilac/plum (magnesium, internal only). Keep the top 30% calm (headline) and the
middle-bottom empty (pouch), and keep fruit to the sides.

## Optional sidecar (same name, .json)

Makes placement exact. All keys optional:

```json
{
  "skus": ["grape_fibre"],
  "surface_y": 0.80,
  "anchor_x": 0.5,
  "pouch_height": 0.5,
  "light": "left",
  "layouts": ["hero_center", "stack_left"],
  "formats": ["feed"],
  "scene_lock": false,
  "allow_no_surface": false,
  "source": "ChatGPT Plus, 4 Dec 2026"
}
```

- `surface_y`: where the pouch's base touches the surface, as a fraction of image height (0 top, 1 bottom).
- `anchor_x`: pouch centre across the image (0 left, 1 right).
- `scene_lock`: put the pouch exactly at the anchor at `pouch_height` (used for the base-scene plate).
- `allow_no_surface`: allow scenes with no table (pouch among fruit); otherwise they are rejected.

## Starter set (already here)

- `grape__base-scene-plinth.png`: your 29 Nov base photo with the pouch and text removed (feed only, pouch
  locked to its original spot).
- `grape__vineyard-grapes.jpg` (Wikimedia, CC0) and `peach__peaches-wood-table.jpg` (USDA, public domain).
- `*__studio-*.png`: generated plain studio sweeps (fallback; real photos look better).
